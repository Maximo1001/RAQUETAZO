from kit import *
# Danza y Zarpazo: petardos encendidos a la espalda, abanicos de fuego y una perla de la suerte que persigue.
TOPE=14000;CARISMA={'cab':1.20,'mano':1.20,'pie':1.18}
RO,OR,VE,AZ,CR='#e02c2c','#ffc83a','#22a868','#2a78e0','#fff4dc'
def petardos(col):
    b=bk(-.02,.30,.110);t=b+V3(.0,.03,.90);P=spl([b,b+[.0,.02,.5],t,t+[.10,.02,.05],t+[.19,.02,.0]],34);G=[(*tub(P,lambda q:.0155*(1-.4*q),10),'#8a3418')]+[(*aro(P[i],base(nor(P[i+1]-P[i-1])),.0165,.0055,16,6),OR) for i in(4,12,20)];pon('Cana',*une(G),'cuerno',ESP);
    for s,e,m in((0,P[-1],7),(1,P[19]+[-.0,0,0],0)):
        if not m: continue
        W=cadena('peta','spine01',[e,e+[0,0,-.12],e+[0,0,-.28],e+[0,0,-.44],e+[0,0,-.58]],r=.05,g=7,k=6,d=.93,c=0);Q=[(*tub([e,e+[0,0,-.56]],.0050,6),CR)];H=[]
        for i in range(9):
            z=-.05-.056*i
            for a in(0,pi/2,pi,3*pi/2): d=V3(cos(a+i*.6),sin(a+i*.6),-1.1);d=nor(d);p=e+V3(0,0,z);Q.append((*tub([p+d*.012,p+d*.070],[.0140,.0140],9),RO if i%3 else OR));H.append((*tub([p+d*.056,p+d*.064],[.0150,.0150],9),OR if i%3 else RO))
        pon('Petardos',*une(Q),'coraza',W,imp=1.5);pon('BandasPetardo',*une(H),'metal',W);f=e+[0,0,-.575];pon('ChispaPetardo',*une(llama(f+[0,0,.02],-.10,.022,s=3)+[(*tub([f,f+V3(cos(a)*.055,sin(a)*.03,sin(a*2)*.05-.02)],[.0045,.0005],5),'#fff08a') for a in np.linspace(0,2*pi,9)[:-1]]),'luz',W)
def tambor(col):
    # banderolas en abanico tras los hombros
    c=bk(0,.60,.075);G=[];Q=[]
    for i,(a,cc) in enumerate(((-66,RO),(-40,AZ),(-14,VE),(14,RO),(40,OR),(66,AZ))):
        a=radians(a);d=V3(sin(a),.10,cos(a));x=V3(cos(a),0,-sin(a));t=c+d*.62;Q.append((*tub([c+d*.05,t],.0070,7),'#8a3418'));R=np.stack([x,d,V3(0,1,0)],1);G+=lamina([(0,.0),(.130,-.055),(.070,-.075),(.120,-.120),(.055,-.125),(.085,-.175),(0,-.165)],t+[0,.004*i,0],R,.0035,cc,OR if cc!=OR else RO,.0048);G+=lamina([(.032+.018*cos(q),-.075+.018*sin(q)*1.4) for q in np.linspace(0,2*pi,9)[:-1]],t+[0,.004*i,0],R,.0060,CR);G.append((*bola(t+d*.012,.0140,8,11),OR))
    pon('Banderolas',*une(G),'tela',ESP,imp=1.5);pon('PalosBanderola',*une(Q),'cuerno',ESP)
PARTES=[petardos,tambor]
