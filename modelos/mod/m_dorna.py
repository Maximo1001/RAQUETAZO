from kit import *
# Puno de Fragua: escudo de clan con runas al rojo a la espalda, yunque de bolsillo y chispas que no se apagan.
TOPE=14000;CARISMA={'cab':1.18,'baja':.014,'pecho':[1.16,1.12],'tripa':[1.10,1.10],'brazo':1.22,'mano':1.28,'pie':1.24}
AC=pal('#2c3044','#565e7c','#8e98b4','#ccd4e4','#ffffff');OR,LA,L2,MA='#f0b84a','#ff7a1c','#ffe05a','#6a3c20'
def escudo(col):
    c=bk(0,.56,.085);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);r=.285;V,F,_=torno(c,[(0,-.012),(r,-.016),(r+.012,.0),(r+.004,.020),(r-.035,.026),(r-.045,.016),(.105,.036),(.098,.050),(.082,.056),(0,.086)],R,52);N=nrm(V,F);k=np.repeat(np.arange(10),52);t=np.tile(np.arange(52),10)*2*pi/52;C=sombra(V,N,AC,12);C[(k==5)|(k==6)]=np.where((np.floor((t+pi/8)/(pi/4))%2>0)[:,None],hx('#a8302c'),hx('#2c4a8c'))[(k==5)|(k==6)];C[(k>=1)&(k<=4)]=AC[2];C[(k==6)|(k==7)|(k==8)]=hx(OR);pon('EscudoClan',V,F,C,'metal',ESP,imp=1.4);G=[];Q=[]
    X=lambda a,q,h:c+R[:,0]*sin(a)*q+R[:,1]*cos(a)*q+R[:,2]*h;S=[[(-1,-1),(-1,1),(.8,.2)],[(0,-1),(0,1)],[(-1,1),(0,0),(1,1),(0,0),(0,-1)],[(-1,-1),(1,1),(1,-1),(-1,1)],[(-1,-1),(-1,1),(1,.4),(-1,0)],[(-1,1),(1,0),(-1,-1)],[(0,-1),(0,1),(1,.2)],[(-1,-1),(0,1),(1,-1)]]
    for i in range(8):
        a=pi/4*i;o=X(a,.176,.034);x=R[:,0]*cos(a)-R[:,1]*sin(a);y=R[:,0]*sin(a)+R[:,1]*cos(a);P=[o+x*u*.026+y*w*.036 for u,w in S[i]]
        for A,B in zip(P,P[1:]): G.append((*tub([A,B],.0070,6),L2 if i%2 else LA))
        Q.append((*bola(X(a+pi/8,r-.012,.024),.0165,8,12),OR))
    G.append((*bola(c+R[:,2]*.084,(.026,.012,.026),8,14),LA));pon('RunasEscudo',*une(G),'luz',ESP,imp=1.4);pon('ClavosEscudo',*une(Q),'metal',ESP)
def yunque(col):
    y,zc,L=medidas();p=V3(-.262,y+.02,zc-.060);W=cadena('yunq','pelvis',[p+[.02,0,.09],p+[0,0,.03],p+[0,0,-.09]],r=.06,g=9,k=9,d=.86,c=64);c=p+[0,0,-.02];v=Vol(c-.13,c+.13,.0050);v.mas(v.caja(c+[0,0,.034],(.030,.066,.018),.004));v.mas(v.tubo([c+[0,-.060,.036],c+[0,-.112,.044]],[.022,.004]),.008);v.mas(v.caja(c+[0,0,.0],(.020,.032,.022),.004),.012);v.mas(v.caja(c+[0,0,-.034],(.034,.052,.013),.004),.012);V,F=v.malla(1);pon('Yunque',V,F,sombra(V,nrm(V,F),AC,20),'metal',W,imp=1.2);pon('CuerdaYunque',*une([(*tub(spl([c+[0,.03,.05],p+[.02,0,.09],c+[0,-.03,.05]],9),.0048,6),'#e8c888')]),'tela',W)
def chispas(col):
    o=CFG['O'];r=rs(6);c=bk(0,.6,.12);G=[]
    for i in range(18): a=2*pi*r.rand();p=c+V3(sin(a)*(.30+.12*r.rand()),.02,cos(a)*(.30+.14*r.rand())+.04);k=.007+.006*r.rand();G.append((*bola(p,(k,k,k*1.7),4,6),[LA,L2,'#ffffff'][i%3]))
    pon('ChispasFragua',*une(G),'luz',{'spine03':1})
PARTES=[escudo,yunque,chispas]
