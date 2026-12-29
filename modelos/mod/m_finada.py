from kit import *
# De Vuelta en un Rato: se ha traido su altar puesto. Arco de flores naranjas con velas y el cesto de la lana con las agujas.
TOPE=14000;CARISMA={'cab':1.22,'mano':1.18,'pie':1.20}
NA,AM,RS,MO,VE,CR='#ff8a1c','#ffc83a','#ff5aa0','#8a4ac8','#2a9a58','#fff6e4'
def arco(col):
    c=bk(0,.18,.110);G=[];Q=[];H=[];r=rs(3)
    for i in range(27):
        t=i/26;a=pi*(1-t);p=c+V3(cos(a)*.47,.0+.012*(-1)**i,.02+sin(a)*.90);o=nor(V3(cos(a),0,sin(a)));k=.056 if i%2 else .046;cc=[NA,AM,NA,RS][i%4]
        for e in(1,):   # cada flor: bola rizada
            V,F=bola(p,(k,k*.80,k),12,18);N=nrm(V,F);q=V-p;w=np.sin(q[:,0]*260+q[:,2]*60)*np.sin(q[:,2]*260-q[:,0]*60)*np.sin(q[:,1]*260);V=V+N*(w*.0070)[:,None];G.append((V,F,mix(hx('#d8540c' if cc==NA else '#e8901c' if cc==AM else '#b82c78'),hx(cc),np.clip(.55+w*.9+.3*N[:,2],0,1))))
        for s in(1,-1): H.append(pluma(p+o*.01,nor(o*.6+V3(0,s*.35,.0)+V3(sin(a)*s,0,-cos(a)*s)*.7),V3(0,1,0),.075,.020,VE,'#8ad05a',None,.02,6))
    pon('ArcoFlores',*une(G),'tela',ESP,imp=1.7);pon('HojasArco',*une(H),'tela',ESP)
    for s in(1,-1):
        for j,(x,h) in enumerate(((.38,.11),(.30,.075))): p=c+V3(s*x,.055,.33+.20*j);Q.append((*tub([p,p+[0,0,h]],[.0195,.0175],14),CR));Q.append((*tub([p-[0,0,.010],p],[.034,.034],14),AM))
    pon('VelasAltar',*une(Q),'coraza',ESP);pon('LlamasAltar',*une([g for s in(1,-1) for j,(x,h) in enumerate(((.38,.11),(.30,.075))) for g in llama(c+V3(s*x,.055,.33+.20*j+h+.008),.060,.013,s=j)]),'luz',ESP)
def cesto(col):
    y,zc,L=medidas();p=V3(-.262,y+.020,zc-.030);W=cadena('cest','pelvis',[p+[.03,0,.13],p+[0,0,.05],p+[0,0,-.08]],r=.07,g=7,k=9,kf=.45,d=.88,c=64);V,F,_=torno(p,[(0,-.075),(.052,-.075),(.066,-.030),(.072,.012),(.074,.020),(.064,.020),(0,.006)],m=32);k=np.repeat(np.arange(7),32);q=np.tile(np.arange(32),7);C=np.where((((q//2)+k)%2>0)[:,None],hx('#e0b070'),hx('#a87440'));C[k==4]=hx('#8a5a30');G=[(V,F,C),(*tub(spl([p+[-.070,0,.018],p+[-.05,0,.10],p+[0,0,.128],p+[.05,0,.10],p+[.070,0,.018]],16),.0070,7),'#a87440')];pon('Cesto',*une(G),'cuerno',W,imp=1.1);G=[]
    for i,(dx,dy,k,cc) in enumerate(((-.028,-.018,.034,RS),(.030,-.012,.032,MO),(.0,.030,.034,'#38b8c8'),(.002,-.010,.030,AM))):
        o=p+V3(dx,dy,.026+.022*(i==3));G.append((*bola(o,k,11,16),cc))
        for j in range(3): G.append((*aro(o,rot(50*j+20*i,35*j,0),k*1.01,.0036,18,5),mix(hx(cc),hx('#ffffff'),.4)))
    pon('Lanas',*une(G),'tela',W,imp=1.2);pon('Agujas',*une([g for s in(1,-1) for g in((*tub([p+V3(s*.01,0,.02),p+V3(-s*.060,-.02,.165)],.0038,6),'#d8dcf0'),(*bola(p+V3(-s*.061,-.02,.169),.0092,7,10),RS))]),'metal',W)
PARTES=[arco,cesto]
PEGA=.035
