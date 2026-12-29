from kit import *
# Dama de las Nieves: aro de fuegos frios que la sigue, abanico de escarcha a la espalda y antifaz de zorro ladeado.
QUITA=OJOS;TOPE=15000;CARISMA={'cab':1.40,'ojo':1.0,'baja':.012,'pecho':1.02,'tripa':1.0,'brazo':1.05,'mano':1.12,'pie':1.08}
AZ,CI,BL,OR,RO,NO='#3a7af0','#8af0ff','#ffffff','#f0c860','#d83048','#1c2a5c'
def cara(col):
    P=pal('#8aa4d8','#c0d4f4','#e4f0ff','#ffffff','#ffffff');Q=mirada(('#f0fcff','#a8dcff'),('#8af4ff','#2a5ad8'),'#0c1430',(16,50),1,P,(.10,.10),(20,20),-.50,'#b8203c',1.16,.42,-.03)
    for s,n in((1,'L'),(-1,'R')):
        c,r=Q[n];G=[(*tub(spl([c+[-s*r*1.15,-r*.75,-r*.70],c+[-s*r*.4,-r*1.0,r*.25],c+[s*r*.5,-r*.95,r*.62],c+[s*r*1.4,-r*.1,r*.85],c+[s*r*2.3,r*.95,r*1.55]],18),lambda t:r*.20*(.3+t*1.1)*(1-t)**.4+.0006,8),'#c8203c')];pon('Rabillo.'+n,*une(G),'cuero','head');G=[(*tub(spl([c+[s*r*.2,-r*.9,-r*1.05],c+[s*r*1.1,-r*.4,-r*.85],c+[s*r*1.7,r*.3,-r*.35]],9),lambda t:r*.10*sin(pi*(.1+.85*t)),7),'#c8203c')];pon('RayaBaja.'+n,*une(G),'cuero','head')
        ceja(n,[c+[-s*r*.45,-r*.8,r*1.45],c+[s*r*.15,-r*.85,r*1.70],c+[s*r*.6,-r*.65,r*1.75]],r*.26,'#c8203c','coraza',.8)
def fuegos(col):
    o=CFG['O'];c=V3(0,hue('spine01',0)[1]+.235,o[2]-.10);G=[]
    for i in range(7):
        a=radians(-126+42*i);p=c+V3(sin(a)*.42,.0+.05*cos(a),cos(a)*.40);k=.034 if i%2 else .044;G+=llama(p-[0,0,k*.9],k*3.3,k,('#48b0ff','#a8f4ff','#ffffff'),i+1);G.append((*bola(p,(k*.62,)*3,9,14),CI))
    pon('FuegosZorro',*une(G),'luz',{'spine02':1},imp=1.6)
def abanico(col):
    c=bk(0,.36,.105);G=[];n=11
    for i in range(n):
        a=radians(-74+148*i/(n-1));d=V3(sin(a),.05,cos(a));G.append(pluma(c+d*.05,d,V3(0,1,0),.37,.040,'#2c4a9c' if i%2 else '#3a62c0','#dff6ff',BL,.012,12));G.append((*tub([c+d*.03+[0,.008,0],c+d*.36+[0,.004,0]],[.0060,.0030],6),OR))
        G.append((*bola(c+d*.405,(.013,.006,.013),4,6),CI))
    pon('AbanicoEscarcha',*une(G),'tela',ESP,imp=1.4);G=[(*tub([c-[0,.02,0],c+[0,.03,0]],[.034,.030],16),OR)]
    for i in range(6): t=2*pi*i/6;x=V3(cos(t),0,sin(t));G+= [(*tub([c+[0,.034,0],c+[0,.034,0]+x*.052],.0050,6),BL)]+[(*tub([c+[0,.034,0]+x*.034,c+[0,.034,0]+x*.034+rot(0,s*52,0)@x*.018],.0038,5),BL) for s in(1,-1)]
    pon('CopoAbanico',*une(G),'metal',ESP,imp=1.2);W=cadena('borl','spine03',[c+[0,.03,-.02],c+[.0,.05,-.14],c+[0,.05,-.28],c+[0,.05,-.42]],r=.03,g=6,k=5,d=.92);H=[]
    for s in(1,-1): P=spl([c+[0,.03,-.02],c+[s*.025,.05,-.14],c+[s*.030,.05,-.28]],14);H+=[(*tub(P,.0080,7),RO),(*bola(P[-1],.0190,9,13),RO),(*tub([P[-1]-[0,0,.012],P[-1]-[0,0,.03],P[-1]-[0,0,.12]],[.010,.022,.027],12),RO),(*aro(P[-1]-[0,0,.022],np.eye(3),.0185,.0050,16,6),OR)]
    pon('BorlasAbanico',*une(H),'tela',W)
PARTES=[cara,fuegos,abanico]
