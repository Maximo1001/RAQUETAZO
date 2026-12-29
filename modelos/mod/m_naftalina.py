from kit import *
# Vino por la luz: farolillo de papel enorme colgado de un junco, con polillas dando vueltas, y el costurero en la cadera.
TOPE=13000;CARISMA={'cab':1.40,'ojo':1.0,'baja':.012,'pecho':1.02,'tripa':1.0,'brazo':1.05,'mano':1.1,'pie':1.06}
MO,M2,LI,CR,OR,RO='#2c1840','#5c3a7c','#a88ac8','#fff4dc','#f0c050','#d84a6a'
def farol(col):
    b=bk(.05,.34,.100);P=spl([b,b+[.05,.03,.42],b+[.10,.05,.86],b+[.22,.02,1.02],b+[.33,-.06,.98]],44);G=[(*tub(P,lambda t:.0125*(1-.55*t),9),'#7a5a3a')]+[(*aro(P[i],base(nor(P[i+1]-P[i-1])),.0125,.0042,14,6),OR) for i in(5,13,21,29,37)];pon('Junco',*une(G),'cuerno',ESP,imp=1.2);e=P[-1];W=cadena('papl','spine01',[e,e+[0,0,-.08],e+[0,0,-.20],e+[0,0,-.32],e+[0,0,-.42]],r=.07,g=8,k=6,kf=.35,d=.94,c=0);c=e+[0,0,-.190];V=[];nu,nv=28,27
    for j in range(nv):
        t=-1+2*j/(nv-1);r=.108*np.sqrt(max(0,1-(t*.90)**2))*(1+.030*(j%2))
        for i in range(nu): a=2*pi*i/nu;V.append(c+V3(cos(a)*r,sin(a)*r,t*.100))
    V=np.array(V);F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)];z=(V[:,2]-c[2])/.1;a=np.arctan2(V[:,1]-c[1],V[:,0]-c[0]);C=mix(hx('#ffb84a'),hx('#fff6cc'),np.clip(1-np.abs(z)*1.15,0,1))
    for k in range(3):   # siluetas de polilla pintadas
        u=(a-2*pi*k/3+pi)%(2*pi)-pi;w=np.abs(u)*.108/.046;C[(((w-.55)**2/.22+(z-.12)**2/.10)<1)|(((w-.42)**2/.12+(z+.30)**2/.05)<1)|((w<.10)&(np.abs(z)<.45))]=hx(M2)
    pon('FarolPapel',V,F,C,'luz',W,imp=2.);G=[(*tub([e,e+[0,0,-.085]],.0035,5),OR),torno(c+[0,0,.098],[(0,.018),(.044,.014),(.052,-.004),(.046,-.008)],m=22,cols=[MO,MO,OR,OR]),torno(c+[0,0,-.098],[(.046,.008),(.052,.004),(.044,-.014),(0,-.018)],m=22,cols=[OR,OR,MO,MO]),(*tub([c+[0,0,-.115],c+[0,0,-.135],c+[0,0,-.215]],[.007,.0165,.0195],10),RO),(*bola(c+[0,0,-.122],.0125,8,11),OR)];pon('TapasFarol',*une(G),'coraza',W);G=[]
    for i in range(4):
        t=2*pi*i/4+.5;p=c+V3(cos(t)*.185,sin(t)*.12,.09*sin(t*2+1));f=nor(V3(-sin(t),cos(t),.3));u=nor(np.cross(f,(0,0,1)));G.append((*tub([p-f*.016,p+f*.016],[.0055,.0040],6),MO))
        for s in(1,-1): G.append(pluma(p+f*.004,nor(u*s+f*.35+V3(0,0,.55)),f,.046,.019,LI,CR,M2,.01,6));G.append(pluma(p-f*.006,nor(u*s-f*.5+V3(0,0,.2)),f,.030,.014,M2,LI,None,.01,5))
    pon('Polillas',*une(G),'tela',W,imp=1.4)
def costura(col):
    y,zc,L=medidas();G=[];Q=[]
    for i,(a,cc) in enumerate(((-62,RO),(-40,'#4ab8d8'),(-20,OR),(58,'#8a5ad8'))):
        a=radians(a);p=V3(sin(a)*.226,y-cos(a)*.206,zc-.045);k=.042;G.append((*tub([p+[0,0,-k*.62],p+[0,0,k*.62]],.0205,14),cc));Q+= [(*tub([p+[0,0,z-.005],p+[0,0,z+.005]],.0270,16),'#c89058') for z in(-k*.75,k*.75)];
        for j in range(4): G.append((*aro(p+[0,0,-k*.45+k*.3*j],np.eye(3),.0205,.0030,14,5),cc))
        Q.append((*tub([p+[0,0,.03],p+[-sin(a)*.03,cos(a)*.03,.055]],.0032,5),OR))
    pon('Hilos',*une(G),'tela',{'root':1});pon('Carretes',*une(Q),'cuerno',{'root':1});p=V3(.236,y+.03,zc-.03);W=cadena('tije','pelvis',[p+[-.01,0,.04],p+[0,0,-.03],p+[0,0,-.15]],r=.02,g=8,k=8,d=.9,c=64);H=[]
    for s in(1,-1): H+=[(*aro(p+[s*.019,0,-.025],FRONTAL,.0165,.0050,18,6),OR),(*tub([p+[s*.010,0,-.040],p+[-s*.006,0,-.075],p+[-s*.010,0,-.150]],[.0055,.0085,.0006],7),'#d8dcf0')]
    pon('Tijeras',*une(H),'metal',W)
PARTES=[farol,costura]
