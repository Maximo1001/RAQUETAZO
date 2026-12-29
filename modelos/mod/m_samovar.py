from kit import *
# A las Cinco: bandeja de tres pisos con pasteles a la espalda y torre de tazas que nunca (casi) se cae.
TOPE=13000;CARISMA={'cab':1.20,'mano':1.16,'pie':1.14,'tripa':[1.10,1.10]}
PO,AZ,OR,RS,CH,CR='#f8faff','#2c5ad0','#f0b84a','#ff8ab8','#6a3420','#ffe8b8'
def bandeja(col):
    c=bk(0,.50,.200)+V3(0,.02,0);G=[(*tub([c+[0,0,-.12],c+[0,0,.56]],.0100,10),OR),(*aro(c+[0,0,.60],FRONTAL,.034,.0085,20,7),OR)];Q=[]
    for z,r in((-.10,.205),(.13,.155),(.35,.108)):
        nu=40;V,F,_=torno(c+[0,0,z],[(0,-.010),(r*.7,-.008),(r*.98,.012),(r,.022),(r*.94,.020),(r*.7,.004),(0,.002)],m=nu);k=np.repeat(np.arange(7),nu);C=np.tile(hx(PO),(len(V),1));C[(k==3)|(k==4)]=hx(AZ);C[k==2]=np.where((np.tile(np.arange(nu),7)[k==2]%4<2)[:,None],hx(AZ),hx(PO));G.append((V,F,C))
        n=max(4,int(r/.028));
        for i in range(n):
            a=2*pi*i/n;p=c+[0,0,z+.010]+V3(cos(a),sin(a),0)*r*.68;k=i%4;s=.030
            if k==0: Q+=[torno(p,[(s*.6,0),(s*.85,.020),(s*.9,.022)],m=12,cols=['#d8903a']*3),torno(p+[0,0,.020],[(s*1.0,.0),(s*.92,.016),(s*.5,.034),(0,.042)],m=12,cols=[RS,RS,'#ffc0dc','#ffffff']),(*bola(p+[0,0,.066],.0088,8,11),'#e02c3c')]
            elif k==1: Q+=[(*aro(p+[0,0,.014],np.eye(3),s*.72,.0135,16,8),'#d8984a'),(*aro(p+[0,0,.019],np.eye(3),s*.72,.0120,16,8),[RS,CH,'#8ae0c8'][i%3])]
            elif k==2: Q+=[(*bola(p+[0,0,.012],(s*.8,s*.8,.012),8,14),'#8ae0c8'),(*bola(p+[0,0,.022],(s*.74,s*.74,.007),6,14),CR),(*bola(p+[0,0,.033],(s*.8,s*.8,.012),8,14),'#8ae0c8')]
            else: v=Vol(p-.05,p+.06,.0055);v.mas(v.caja(p+[0,0,.020],(s*.72,s*.72,.018),.003,rot(0,0,40*i)));V,F=v.malla(1);C=np.tile(hx(CH),(len(V),1));C[np.abs(V[:,2]-p[2]-.020)<.0045]=hx(CR);C[V[:,2]>p[2]+.034]=hx('#ffe0ec');Q.append((V,F,C))
    pon('Tresillo',*une(G),'coraza',ESP,imp=1.3);pon('Pasteles',*une(Q),'coraza',ESP,imp=1.5)
def tazas(col):
    a=hue('upperarm01.R',0)+V3(-.030,.0,.100);B={'upperarm01.R':.6,'shoulder01.R':.4};G=[];x=0
    for i in range(4):
        x+=(.012,-.018,.022,-.014)[i];p=a+V3(x,(.006,-.008,.006,.0)[i],.056*i);R=rot((-1)**i*5,(-1)**i*7,i*70);cc=[AZ,RS,'#38b0a0',OR][i];V,F,_=torno(p,[(0,-.005),(.044,-.002),(.050,.005),(.018,.004),(.020,.010),(.034,.030),(.039,.050),(.036,.050),(.028,.026),(0,.016)],R,22);k=np.repeat(np.arange(10),22);C=np.tile(hx(PO),(len(V),1));C[(k==2)|(k==6)|(k==7)]=hx(OR);C[k==5]=hx(cc);C[k>=8]=hx('#b0683a');G.append((V,F,C));G.append((*aro(p+R@V3(.044,0,.030),R@np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1),.0135,.0040,14,6),PO))
    pon('TorreTazas',*une(G),'coraza',B,imp=1.6);t=a+V3(x,0,.056*3+.07);pon('VaporTaza',*une([(*tub(spl([t,t+[.012,0,.03],t+[-.008,0,.06],t+[.006,0,.095]],10),lambda q:.0085*sin(pi*(.12+.86*q)),7),'#ffffff')]),'pelo',B)
PARTES=[bandeja,tazas]
PEGA=.07
