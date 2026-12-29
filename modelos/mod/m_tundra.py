from kit import *
# El Yeti Bueno: lleva un iglu a la espalda, con la luz encendida, por si alguien necesita refugio.
TOPE=14000;CARISMA={'cab':1.24,'baja':.030,'pecho':[1.34,1.26],'tripa':[1.26,1.26],'cadera':1.12,'brazo':1.38,'mano':1.46,'pierna':1.20,'pie':1.36}
MA,RO,OR,NE,CU='#7a4a2a','#d8402c','#ffc83c','#2a2438','#f4d8a0'
def iglu(col):
    c=bk(0,.64,.140);R=np.eye(3);v=Vol(c+[-.29,-.12,-.12],c+[.29,.26,.31],.0070);v.mas(v.ell(c,(.250,.200,.250)));v.menos(v.caja(c+[0,0,-.30],(.4,.4,.29),.005));v.mas(v.tubo([c+[0,.10,.035],c+[0,.235,.035]],[.100,.096]),.01);v.menos(v.tubo([c+[0,.12,.028],c+[0,.30,.028]],[.066,.066]),.006);V,F=v.malla();N=nrm(V,F);q=V-c;z=np.clip(q[:,2]/.052,0,99);f=np.floor(z);a=np.arctan2(q[:,1],q[:,0]);n_=np.maximum(4,np.round(16*np.sqrt(np.clip(1-(q[:,2]/.27)**2,0,1))));u=(a/(2*pi)*n_*1.6+.5*(f%2))%1;j=np.maximum(np.exp(-((z%1)-.0)**2/.012)+np.exp(-((z%1)-1)**2/.012),np.exp(-(u**2)/.004)+np.exp(-((u-1)**2)/.004));j=np.clip(j,0,1)*(np.hypot(q[:,0],q[:,2]-.035)>.10);V=V-N*(.008*j)[:,None];C=sombra(V,N,pal('#5a7ab8','#8ab0e0','#bcdcf8','#e4f4ff','#ffffff'),14);C=mix(C,hx('#5a86c8'),j*.75);pon('Iglu',V,F,C,'cuerno',ESP,imp=1.6)
    pon('LuzIglu',*une([(*bola(c+[0,.135,.030],(.062,.010,.062),9,16),'#ffb83a'),(*bola(c+[0,.143,.022],(.034,.008,.038),8,14),'#fff0a0')]),'luz',ESP);G=[(*tub([c+[-.29,0,-.012],c+[.29,0,-.012]],.0220,9),MA)]
    for x in(-.20,-.07,.07,.20): G.append((*tub([c+[x,-.10,-.020],c+[x,.22,-.020]],.0170,8),MA))
    for s in(1,-1): G.append((*tub([c+[s*.215,-.05,-.02],c+[s*.215,.02,.30],c+[s*.16,.03,.37]],.0130,8),MA))
    pon('TarimaIglu',*une(G),'cuerno',ESP);p=c+V3(.120,.02,.205);pon('ChimeneaIglu',*une([(*tub([p,p+[0,0,.095]],[.022,.022],12),'#5a6078'),(*tub([p+[0,0,.095],p+[0,0,.115]],[.034,.030],12),'#3a4058')]),'metal',ESP);pon('HumoIglu',*une([(*bola(p+[.012*sin(i*2),.012*i,.145+.042*i],(.020+.008*i,)*3,8,12),'#ffffff' if i%2 else '#d8e4f8') for i in range(4)]),'pelo',ESP)
    f=c+V3(-.215,.02,.335);W=cadena('faro','spine03',[f,f+[-.01,0,-.05],f+[-.01,0,-.13]],r=.04,g=8,k=6,d=.92);G=[(*tub([f,f+[0,0,-.045]],.0045,6),NE),torno(f+[0,0,-.070],[(0,.030),(.026,.020),(.030,.012)],m=12,cols=[OR]*3),torno(f+[0,0,-.140],[(.030,.012),(.026,.0),(0,-.004)],m=12,cols=[OR]*3)]+[(*tub([f+V3(cos(a)*.027,sin(a)*.027,-.06),f+V3(cos(a)*.027,sin(a)*.027,-.13)],.0035,5),OR) for a in np.linspace(0,2*pi,5)[:-1]];pon('FarolIglu',*une(G),'metal',W);pon('LlamaFarol',*bola(f+[0,0,-.095],(.020,.020,.028),9,13),'#ffd23a','luz',W);pon('TirantesIglu',*une(correas_esp('#8a4a24',.14,.022)),'cuero',ESP)
def pajaro(col):
    # pinguinito... pollito de nieve durmiendo en su cabeza
    import lib
    o=CFG['O'];H=np.vstack([p['V'] for p in lib.VIEJO if p.get('cab')] or [np.array([o])])+[0,0,CFG['off']] if 0 else None;c=E(0,.02,.330);v=Vol(c-.09,c+.10,.0040);v.mas(v.ell(c,(.044,.050,.040)));v.mas(v.ell(c+[0,-.030,.034],(.030,.030,.028)),.02);V,F=v.malla();N=nrm(V,F);G=[(V,F,mix(hx('#a8c4e8'),hx('#ffffff'),np.clip(N[:,2]*.6+.6,0,1))),(*tub([c+[0,-.056,.034],c+[0,-.074,.030]],[.0085,.0008],7),OR)]
    for s in(1,-1): G.append((*tub(spl([c+[s*.022,-.050,.042],c+[s*.015,-.058,.037],c+[s*.008,-.058,.042]],7),.0026,5),NE));G.append(pluma(c+[s*.036,-.004,.006],nor(V3(s*.3,.9,-.2)),V3(s,0,.2),.058,.018,'#dceaff','#8ab0e0',None,.01,7))
    pon('PolloNieve',*une(G),'pelo','head',imp=1.3)
PARTES=[iglu,pajaro]
PEGA=.035
