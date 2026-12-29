from kit import *
# El Laberinto: arranco la puerta y se la quedo de escudo. Disco de bronce con el laberinto en relieve y el hilo rojo que aun arrastra.
QUITA=OJOS;TOPE=16000;CARISMA={'cab':1.36,'baja':.030,'pecho':[1.36,1.26],'tripa':[1.14,1.12],'cadera':1.12,'brazo':1.40,'mano':1.40,'pierna':1.24,'pie':1.24}
OR,ON,BR,RO='#ffd060','#a8701c','#c88a34','#e0303a'
def cara(col):
    Q=mirada(('#ffe9c0','#e8a860'),('#ff9a2a','#a82c14'),'#160a10',(19,48),-1,pal('#241410','#4a2a1c','#7a4a30','#a87048','#d8a878'),(.26,.06),(20,22),-.50,None,1.06,.40,-.04)
    for s,n in((1,'L'),(-1,'R')): c,r=Q[n];ceja(n,[c+[-s*r*1.0,-r*.8,r*.62],c+[s*r*.1,-r*.95,r*.95],c+[s*r*1.2,-r*.25,r*1.15],c+[s*r*1.9,r*.6,r*1.0]],r*.52,'#241410','pelo',.9)
    a=(Q['L'][0]+Q['R'][0])/2;r=Q['L'][1]
def escudo(col):
    c=bk(0,.62,.120);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);r=.262;pr=[(0,-.012),(r-.01,-.020),(r+.006,-.006),(r+.006,.012),(r-.018,.018),(r-.030,.004),(.10,.012),(0,.018)];V,F,_=torno(c,pr,R,56);N=nrm(V,F);C=sombra(V,N,pal('#3a2410','#7a4c1c','#b87c2c','#e8b04c','#ffe8a0'),12);k=np.repeat(np.arange(len(pr)),56);C[k==5]=hx('#5a3414');C[(k==6)|(k==7)]=mix(hx('#7a4c1c'),hx('#b87c2c'),np.clip(.5+.6*ruido(V[(k==6)|(k==7)],18,2),0,1));pon('Escudo',V,F,C,'metal',ESP,imp=1.2);G=[];X=lambda a,q,h=.016:c+R[:,0]*sin(a)*q+R[:,1]*cos(a)*q+R[:,2]*(h-.010*(q/r))
    for j,(q,ga) in enumerate(((.062,(.4,)),(.098,(2.9,)),(.134,(1.2,)),(.170,(4.4,)),(.206,(.2,)))):   # muros concentricos con su hueco
        g=.20/(q/.10);A=np.linspace(ga[0]+g,ga[0]+2*pi-g,64);G.append((*tub([X(a,q,.024) for a in A],.0098,7,up=tuple(R[:,2])),OR));w=ga[0]+g if j%2 else ga[0]-g;G.append((*tub([X(w,q,.024),X(w,q+.036,.022)],.0092,7),OR))
        for e in(1.7,): G.append((*tub([X(ga[0]+e+j,q,.024),X(ga[0]+e+j,q-.034,.024)],.0085,7),OR))
    for i in range(16): t=2*pi*i/16;G.append((*bola(X(t,r-.006,.022),.0120,8,12),ON))
    pon('Laberinto',*une(G),'metal',ESP,imp=1.5);H=[]   # hilo de Ariadna resolviendo el laberinto
    P=spl([X(.2,.262,.030),X(.2,.188,.034),X(1.8,.188,.034),X(3.4,.188,.034),X(4.4,.186,.034),X(4.4,.152,.034),X(3.0,.152,.034),X(1.2,.152,.034),X(1.2,.116,.034),X(2.1,.116,.034),X(2.9,.114,.034),X(2.9,.080,.034),X(1.6,.080,.034),X(.4,.080,.034),X(.4,.030,.034)],110);H.append((*tub(P,.0056,7),RO));H.append((*bola(c+R[:,2]*.030,(.030,.024,.030),10,16),RO));pon('Hilo',*une(H),'tela',ESP,imp=1.3)
    b=X(.2,.262,.030);Q=spl([b,b+[.03,.04,-.12],b+[.06,.05,-.36],b+[.03,.10,-.60]],20);W=cadena('hilo','spine02',Q[[0,6,13,19]],r=.02,g=6,k=4,d=.93);pon('CaboHilo',*une([(*tub(Q,.0056,6),RO)]),'tela',W);G=[(*bola(Q[-1],.040,12,18),RO)]+[(*tub([Q[-1]+rot(40*j,25*j,0)@V3(cos(t),sin(t),0)*.0405 for t in np.linspace(0,2*pi,23)],.0045,5,cap=False),['#ff6a6a','#a81c28'][j%2]) for j in range(6)];pon('Ovillo',*une(G),'tela',W)
def piedras(col):
    # trozo de muro que se le quedo clavado en el cuerno izquierdo
    o=CFG['O'];import lib
    V=np.vstack([p['V'] for p in lib.VIEJO if 'cuern' in p['n'].lower() or 'asta' in p['n'].lower()] or [np.array([o-[0,0,CFG['off']]])])+[0,0,CFG['off']];L=V[V[:,0]>0] if (V[:,0]>0).any() else V;x=L[L[:,0].argmax()];p=L[np.argmin(np.abs(L[:,0]-x[0]*.72))];G=[];r=rs(3)
    for i in range(7): c=p+V3((r.rand()-.5)*.05,(r.rand()-.5)*.04,(r.rand()-.5)*.06);v=Vol(c-.045,c+.045,.0050);v.mas(v.caja(c,(.026,.022,.017),.004,rot(*(r.rand(3)*70))));V,F=v.malla(1);N=nrm(V,F);G.append((V,F,mix(hx('#6a6478'),hx('#d0c8d0'),np.clip(N[:,2]*.6+.5,0,1))))
    for i in range(6): c=p+V3((r.rand()-.5)*.08,-.02,.03+.03*r.rand());G.append(pluma(c,nor(V3(r.rand()-.5,-.4,.6)),V3(0,-1,.3),.045,.012,'#4a9a3c','#8ad05a',None,.004,6))
    pon('MuroCuerno',*une(G),'cuerno','head')
PARTES=[cara,escudo,piedras]
