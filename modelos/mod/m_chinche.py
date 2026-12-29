from kit import *
# Pum: mascota de baba dentro (y fuera) de un frasco, bombas de colores a la cintura y nube toxica de buen rollo.
TOPE=11000;CARISMA={'cab':1.14,'mano':1.18,'pie':1.18}
VE,V2,FU,NE,OR,AM,MO='#8af03a','#e0ff8a','#ff3a9c','#1e1a2e','#f0b83c','#ffe04a','#8a4af0'
def baba(col):
    a=hue('upperarm01.L',0)+V3(.025,-.010,.098);B={'upperarm01.L':.6,'shoulder01.L':.4};v=Vol(a+[-.09,-.09,-.08],a+[.09,.09,.12],.0040);v.mas(v.ell(a+[0,0,.004],(.052,.048,.050)));v.mas(v.ell(a+[0,0,-.022],(.066,.060,.024)),.02);v.mas(v.tubo([a+[0,0,.04],a+[.010,0,.084]],[.020,.006]),.018)
    for x,y,l in((.05,-.02,.05),(-.045,-.03,.04),(.02,-.055,.055)): v.mas(v.tubo([a+[x,y,-.02],a+[x*1.1,y*1.1,-.02-l]],[.013,.009]),.010)
    V,F=v.malla();N=nrm(V,F);pon('Baba',V,F,mix(hx('#4ab82a'),hx(V2),np.clip(N[:,2]*.7+.5,0,1)),'gema',B,imp=1.4);G=[]
    for s in(1,-1): G+=[(*bola(a+[s*.020,-.046,.018],(.0125,.0065,.0145),9,12),'#ffffff'),(*bola(a+[s*.020,-.0515,.017],(.0065,.0040,.0085),7,10),NE)]
    G+=[(*tub(spl([a+[-.012,-.051,-.004],a+[0,-.053,-.011],a+[.012,-.051,-.004]],8),.0032,5),NE)];pon('CaraBaba',*une(G),'ojo',B,imp=1.3)
def bombas(col):
    y,zc,L=medidas()
    for i,(a,cc) in enumerate(((-66,FU),(62,AM),(98,MO))):
        a=radians(a);p=V3(sin(a)*.250,y-cos(a)*.225,zc-.055);W=cadena(f'bom{i}','pelvis',[p+[0,0,.055],p,p+[0,0,-.10]],r=.05,g=8,k=10,d=.86,c=64);c=p+[0,0,-.030];V,F=bola(c,.045,14,20);q=(V-c)/.045;C=np.tile(hx(cc),(len(V),1));C[np.abs(q[:,2])<.17]=hx(NE);o=V3(sin(a),-cos(a),0);x=np.cross((0,0,1),o);u,w=q@x,q[:,2]
        G=[(V,F,C),(*tub([c+[0,0,.040],c+[0,0,.056]],[.0165,.0165],12),OR),(*tub(spl([c+[0,0,.056],c+[.010,0,.072],p+[0,0,.055]],8),.0042,6),'#fff0d0')]
        for s in(1,-1): G.append((*bola(c+o*.0415+x*s*.014+[0,0,.018],(.0065,.0065,.0065),7,10),'#ffffff'))
        pon(f'Bomba{i}',*une(G),'coraza',W);pon(f'Chispa{i}',*bola(c+[.010,0,.074],.0085,7,10),'#fff08a','luz',W)
def nubecilla(col):
    o=CFG['O'];c=bk(-.05,.0,.18)*[1,1,0]+[0,0,o[2]+.10];pon('NubePum',*une(nube(c,(.120,.050,.060),12,.056,3,('#5ac83a','#f0ffb0'))+nube(c+[.09,.02,.09],(.050,.03,.04),6,.038,5,('#c83a9c','#ffc0e8'))),'pelo',{'spine01':1},imp=1.2);G=[]
    for a in np.linspace(-1.3,1.3,7): d=V3(sin(a),0,cos(a));G.append((*tub([c+d*.165,c+d*.215,c+d*.225],[.0095,.0060,.0006],6),AM))
    pon('RayosPum',*une(G),'luz',{'spine01':1})
PARTES=[baba,bombas,nubecilla]
