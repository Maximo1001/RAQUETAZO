from kit import *
# Roca que Baila: antorchas encendidas cruzadas a la espalda y un tiki de madera tallada que hace los coros.
TOPE=13000;CARISMA={'cab':1.22,'baja':.022,'pecho':[1.26,1.20],'tripa':[1.12,1.12],'brazo':1.26,'mano':1.36,'pierna':1.14,'pie':1.26}
MA=pal('#2e180e','#5e3018','#965228','#c88448','#f4c484');RO,AM,VE,CR='#d8342c','#ffc83a','#3a9a48','#fff0c8'
def antorchas(col):
    c=bk(0,.55,.110);G=[];Q=[];K=[]
    for s in(1,-1):
        d=nor(V3(s*.52,0,.85));o=c+V3(0,.020*(s>0),0);t=o+d*.47;G.append((*tub([o-d*.33+d*.80*q for q in np.linspace(0,1,22)],lambda q:.0165+.0016*sin(q*50),10),'#a8683a'))
        for q in(-.26,-.05,.18,.30): K.append((*aro(o+d*q,base(d),.0175,.0068,16,7),RO if q<0 else AM))
        V,F,_=torno(t-d*.03,[(.017,-.06),(.034,-.01),(.050,.045),(.054,.060),(.044,.060),(.036,.020),(0,.015)],base(d),16);w=np.sin(np.arctan2((V-t)[:,1],(V-t)@base(d)[:,0])*8+(V-t)@d*160);G.append((V,F,mix(hx('#8a5028'),hx('#e8b070'),np.clip(.5+.8*w,0,1))));Q+=llama(t+d*.02,.21,.050,('#ff5a1c','#ffa82a','#fff08a'),4+s)
    pon('Antorchas',*une(G),'cuerno',ESP,imp=1.3);pon('AtadosAntorcha',*une(K),'tela',ESP);pon('FuegoAntorcha',*une(Q),'luz',ESP,imp=1.4)
def tiki(col):
    c=bk(0,.42,.150);v=Vol(c+[-.17,-.12,-.24],c+[.17,.15,.24],.0056);v.mas(v.ell(c,(.112,.082,.185)));v.menos(v.caja(c+[0,0,-.24],(.3,.3,.06),.01));v.menos(v.caja(c+[0,0,.235],(.3,.3,.06),.01))
    for s in(1,-1): v.mas(v.ell(c+[s*.042,.072,.060],(.040,.026,.036)),.010);v.menos(v.ell(c+[s*.042,.098,.058],(.021,.016,.017)),.004);v.mas(v.tubo([c+[s*.085,.062,.125],c+[s*.010,.090,.100]],[.017,.021]),.010);v.mas(v.ell(c+[s*.112,0,.040],(.022,.040,.055)),.01)
    v.mas(v.tubo([c+[0,.085,.090],c+[0,.112,.010]],[.016,.026]),.012);v.mas(v.ell(c+[0,.070,-.075],(.082,.030,.058)),.010);v.menos(v.ell(c+[0,.100,-.075],(.058,.030,.032)),.006);V,F=v.malla();N=nrm(V,F);C=sombra(V,N,MA,16);q=V-c;C=mix(C,MA[0],np.clip(np.sin(q[:,2]*150+ruido(V,20,2)*4)*2-1.4,0,1)*.6);C[(np.hypot(q[:,0],(q[:,2]+.075)*1.6)<.058)&(q[:,1]>.066)&(q[:,1]<.098)]=hx('#3a0c10');C[(np.abs(q[:,2]-.170)<.012)]=hx(RO);C[(np.abs(q[:,2]-.148)<.007)]=hx(AM);pon('Tiki',V,F,C,'cuerno',ESP,imp=1.7);G=[]
    for i in range(8): x=-.046+.0131*i;z=-.052-.010*(1-(x/.05)**2)*-1;G.append((*tub([c+[x,.080,-.048],c+[x,.084,-.066]],[.0062,.0052],6),CR));G.append((*tub([c+[x,.080,-.102],c+[x,.084,-.086]],[.0062,.0052],6),CR))
    pon('DientesTiki',*une(G),'cuerno',ESP);pon('OjosTiki',*une([(*bola(c+[s*.042,.090,.058],(.0125,.008,.0105),8,12),AM) for s in(1,-1)]),'luz',ESP);G=[]
    for i in range(16): a=radians(-90+12*i);d=nor(V3(sin(a),.25,cos(a)*.9+.35));G.append(pluma(c+V3(sin(a)*.075,.0,.165),d,V3(0,1,0),.105,.024,VE,'#a8f07a',None,.02,7))
    pon('HojasTiki',*une(G),'tela',ESP)
PARTES=[antorchas,tiki]
