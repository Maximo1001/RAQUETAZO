from kit import *
# Bigote de Polvora: canon de bronce al hombro (de verdad), balas en red y el mapa donde siempre gana.
TOPE=14000;CARISMA={'cab':1.14,'baja':.008,'pecho':[1.14,1.12],'tripa':[1.12,1.12],'brazo':1.10,'mano':1.20,'pie':1.18}
BR=pal('#4a2410','#8a5420','#d0923c','#f4c860','#fff4c0');RO,NE,OR,CR='#c8282c','#1c1c2c','#f0b83c','#fff0d0'
def canon(col):
    c=bk(.02,.70,.110);d=nor(V3(.42,-.20,.88));R=base(d);pr=[(0,-.265),(.018,-.258),(.022,-.240),(.050,-.225),(.074,-.200),(.078,-.150),(.070,-.140),(.074,-.128),(.068,-.118),(.062,.06),(.068,.070),(.068,.086),(.060,.096),(.055,.215),(.066,.232),(.076,.262),(.074,.280),(.052,.282),(.046,.240),(0,.20)];V,F,_=torno(c,pr,R,36);N=nrm(V,F);C=sombra(V,N,BR,12);k=np.repeat(np.arange(len(pr)),36);C[k>=17]=hx('#1a1218');C[np.isin(k,(6,7,10,11,15))]=BR[3];pon('Canon',V,F,C,'metal',ESP,imp=1.6);G=[]
    x=R[:,0]
    for s in(1,-1): G.append((*tub([c+x*s*.05-d*.02,c+x*s*.100-d*.02],[.022,.020],12),'#8a5420'))
    for j in range(2): q=c-d*(.02-.10*j)+nor(V3(0,1,0)-d*d[1])*.070;G.append((*aro(q,np.stack([d,nor(V3(0,1,0)-d*d[1]),x],1),.024,.0078,18,7),'#d0923c'))
    pon('AsasCanon',*une(G),'metal',ESP);m=c+d*.29;pon('HumoCanon',*une(nube(m+d*.05+[0,0,.02],(.032,.032,.045),8,.036,4,('#6a6480','#f0ecf8'))),'pelo',ESP);e=c-d*.18+nor(V3(0,1,0)-d*d[1])*.078;pon('Mecha',*une([(*tub(spl([e,e+[.01,.03,.02],e+[-.01,.05,.05]],8),.0042,6),CR)]),'tela',ESP);pon('ChispaMecha',*une(llama(e+[-.01,.05,.05],.045,.011,s=2)),'luz',ESP);pon('CorreaCanon',*une(correas_esp('#5a2c18',.125,.016)),'cuero',ESP)
def balas(col):
    y,zc,L=medidas();p=V3(.232,y+.030,zc-.040);W=cadena('bala','pelvis',[p+[-.02,0,.12],p+[0,0,.05],p+[0,0,-.07]],r=.055,g=8,k=9,kf=.4,d=.88,c=64);G=[(*bola(p+q,.036,11,16),NE) for q in(V3(-.026,-.020,-.030),V3(.030,-.014,-.032),V3(.002,.030,-.030),V3(.002,-.004,.022))]+[(*bola(p+q+[-.010,-.026,.018],.0075,6,8),'#8a90b0') for q in(V3(-.026,-.020,-.030),V3(.030,-.014,-.032),V3(.002,-.004,.022))];pon('Balas',*une(G),'coraza',W);G=[(*tub([p+[0,0,-.008]+V3(cos(a)*cos(t)*.074,sin(a)*cos(t)*.074,sin(t)*.080) for t in np.linspace(0,2*pi,23)],.0034,5,cap=False),'#e8d0a0') for a in np.linspace(0,pi,6)[:-1]]+[(*tub([p+[0,0,.070],p+[-.02,0,.12]],.0062,6),'#c89858')];pon('RedBalas',*une(G),'tela',W)
    m=V3(-.215,y-.050,zc-.010);d=nor(V3(-.10,-.2,1));P=[m+d*t for t in(-.115,.115)];pon('Mapa',*une([(*tub(P,.0300,16),'#ecd8a4'),(*tub([P[0]-d*.001,P[0]-d*.004],.020,14),'#b08c54'),(*tub([P[1]+d*.001,P[1]+d*.004],.020,14),'#b08c54'),(*aro(m,base(d),.031,.0085,20,7),RO),(*bola(m+V3(-.008,-.034,0),(.012,.006,.012),8,12),RO)]),'cuerno',{'root':1})
PARTES=[canon,balas]
