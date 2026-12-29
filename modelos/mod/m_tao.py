from kit import *
QUITA=OJOS;TOPE=16000
MA=pal('#2a1810','#54301c','#8a5630','#c08a50','#f0c890');OR,ON='#f2b93c','#a4691a'
def cara(col):
    Q=mirada(('#ffd45a','#f08a1c'),('#ff9a24','#8a2c10'),'#140c14',(21,46),0,MA,(.40,.12),(-7,-5),-.66,OR,1.04,.12,-.06)
    # cejas-calamo enormes, una mas alta que la otra
    for s,n in((1,'L'),(-1,'R')):
        c,r=Q[n];b=c+[s*-r*.3,-r*.35,r*(1.0+(.22 if s>0 else 0))];d=nor(V3(s*.86,.16,.50+(.14 if s>0 else 0)));pon('Calamo.'+n,*une([pluma(b+V3(0,.004*k,-.010*k),nor(d+V3(0,0,-.16*k)),V3(0,-1,.25),r*(3.4-.7*k),r*(.46-.05*k),['#54301c','#8a5630','#c08a50'][k],['#c08a50','#f0c890','#fbf0cc'][k],'#241838' if k==0 else None,.02,11) for k in range(3)]),'cuerno','head',imp=1.5)
def libros(col):
    y,zc,L=medidas();G=[];M=[];z=zc+L*.04;r=rs(8);CO=['#a82838','#1f7a66','#3a4aa0','#c08428','#6a3c84','#a06838','#d8444c','#2c8a9c']
    for i in range(8):
        h=.038+.022*r.rand();w=.150-.007*i+.024*r.rand();dp=.066;an=(r.rand()-.5)*20;R=rot(0,0,an);c=V3((r.rand()-.5)*.030,y+.250,z+h/2);v=Vol(c-.19,c+.19,.0062);v.mas(v.caja(c,(w*.94,dp*.92,h/2-.004),.003,R));V,F=v.malla();N=nrm(V,F);G.append((V,F,mix(hx('#c8a868'),hx('#fbf0cc'),np.clip(.5+.5*np.sin(V[:,2]*900),0,1))))
        for q in(1,-1): V,F=(lambda vv:(vv.mas(vv.caja(c+[0,0,q*(h/2-.003)],(w,dp,.005),.003,R)),vv.malla())[1])(Vol(c-.19,c+.19,.0056));G.append((V,F,CO[i]))
        V,F=(lambda vv:(vv.mas(vv.caja(c+R@V3(0,dp-.002,0),(w,.006,h/2),.004,R)),vv.malla())[1])(Vol(c-.19,c+.19,.0056));u=(V-c)@R;C=np.tile(hx(CO[i]),(len(V),1));C[(np.abs(np.abs(u[:,0])-w*.6)<.007)|(np.abs(np.abs(u[:,0])-w*.78)<.004)]=hx(OR);G.append((V,F,C));z+=h+.002
    pon('Libros',*une(G),'cuero',{'spine02':.6,'spine04':.4},imp=1.3)
    for x in(-.085,.085): M.append((*tub([V3(x,y+.170,zc+L*.02),V3(x,y+.328,zc+L*.02),V3(x,y+.332,z+.006),V3(x,y+.172,z+.006)],.0095,7,forma=lambda q:(.6,1.3)),'#54301c'))
    for s in(1,-1): M.append((*tub(spl([(s*.085,y+.176,z),(s*.160,y+.05,zc+L*1.22),(s*.180,y-.10,zc+L*1.08),(s*.205,y-.150,zc+L*.74),(s*.215,y+.0,zc+L*.40),(s*.11,y+.180,zc+L*.20)],28),.0150,8,forma=lambda q:(.5,1.2)),'#8a5630'))
    pon('CorreasLibros',*une(M),'cuero',{'spine02':.7,'spine03':.3})
    p=V3(.03,y+.250,z+.062);pon('Farol',*une([torno(p,[(.050,-.056),(.056,-.050),(.044,-.042)],m=16,col=ON),torno(p,[(.044,.044),(.058,.050),(.030,.072),(.007,.084)],m=16,col=OR)]+[(*tub([p+V3(cos(a)*.044,sin(a)*.044,z_) for z_ in(-.044,.046)],.0046,6),OR) for a in np.linspace(0,2*pi,7)[:-1]]+[(*aro(p+[0,0,.098],rot(90,0,0),.017,.0044,16,6),OR)]),'metal',{'spine02':1});pon('LuzFarol',*bola(p,(.031,.031,.038),10,14),'#ffe08a','luz',{'spine02':1})
    # paginas sueltas asomando entre los libros
    Q=[]
    for i in range(6): a=(i-2.5)*.045;b=V3(a,y+.300,zc+L*(.15+.13*i));V,F=tub([b,b+[.01,.05,-.012],b+[.02*(i%2),.085,-.045]],.034,8,up=(1,0,0),forma=lambda q:(1,.06));Q.append((V,F,['#fbf0cc','#ecd8a4'][i%2]))
    pon('Hojas',*une(Q),'tela',{'spine02':.6,'spine04':.4})
PARTES=[cara,libros]
CARISMA={'cab':1.50,'baja':.022,'pecho':[1.14,1.14],'tripa':[1.20,1.20],'brazo':1.15,'mano':1.20,'pierna':1.1,'pie':1.18}
