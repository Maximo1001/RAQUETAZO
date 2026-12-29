from kit import *
QUITA=OJOS;TOPE=9000
NO=pal('#0c0e22','#1a1f3e','#2c3464','#4a569a','#8494d0')
def cara(col):
    Q=mirada(('#ffe27a','#f0a030'),('#ffd23f','#c8401c'),'#120c18',(19,44),0,pal('#5a0c18','#9c1a28','#d8303c','#f06a50','#ffb090'),(.02,-.06),(16,14),-.50,'#1a1f3e',1.0,.42)
    for s,n in((1,'L'),(-1,'R')): c,r=Q[n];pon('Kohl.'+n,*tub(spl([c+[s*r*.2,-r*.95,-r*.25],c+[s*r*1.15,-r*.2,-r*.05],c+[s*r*1.75,r*1.1,r*.55]],14),lambda t:r*.17*(1-t)**.6+.0006,8),'#1a1f3e','cuero','head')
def saya(col):
    # funda de laca carmesi cruzada a la espalda, con cordon, y sombrilla de papel plegada
    y,zc,L=medidas();a,b=V3(-.250,y+.185,zc+L*1.32),V3(.215,y+.235,zc-.06);P=[a+(b-a)*t+V3(0,.020*sin(pi*t),.030*sin(pi*t)) for t in np.linspace(0,1,26)];d=nor(b-a);G=[(*tub(P,lambda t:.0205*(1-.18*t),12,up=(0,1,0),forma=lambda q:(.72,1.12)),mix(hx('#8a1626'),hx('#e0343c'),np.repeat(np.linspace(1,.2,26),12))),(*tub([P[-1]-d*.02,P[-1]+d*.030],.0225,12),'#f0b83c')]
    g0=P[0];G+= [(*tub([g0,g0-d*.012],[.034,.034],14),'#f0b83c'),(*tub([g0-d*.012,g0-d*.155],[.0150,.0165],12),mix(hx('#1a1f3e'),hx('#fbf0dc'),(np.repeat(np.arange(2),12)*0).astype(float))),(*bola(g0-d*.160,.019,8,12),'#f0b83c')]
    for i in range(6): G.append((*aro(g0-d*(.030+.020*i),base(d),.0172,.0042,14,6),'#fbf0dc'))
    pon('Saya',*une(G),'coraza',{'spine02':.7,'spine03':.3});p=P[6];W=cadena('sage','spine02',[p+[0,.03,0],p+[.01,.05,-.09],p+[.0,.06,-.19]],r=.02,g=6,k=6,d=.9);pon('Sageo',*une([(*tub(spl([p+[0,.03,0],p+[.01,.05,-.09],p+[0,.06,-.17]],12),.0085,8),'#f0b83c'),(*tub([p+[0,.06,-.165],p+[0,.06,-.185],p+[0,.06,-.235]],[.008,.019,.023],10),'#f0b83c'),(*aro(p,base(d),.028,.0085,20,7),'#f0b83c')]),'tela',W)
PARTES=[cara,saya]
CARISMA={'cab':1.30,'baja':.012,'pecho':[1.08,1.08],'tripa':[1.04,1.04],'brazo':1.05,'mano':1.15,'pierna':1.0,'pie':1.12}
