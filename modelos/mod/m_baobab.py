from kit import *
# Fiesta en Paz: lleva un templete dorado a la espalda con su campana, guirnaldas de flores y un ratoncito rezando dentro.
TOPE=14000;CARISMA={'cab':1.22,'baja':.022,'pecho':[1.22,1.18],'tripa':[1.26,1.24],'brazo':1.18,'mano':1.24,'pierna':1.1,'pie':1.24}
OR,ON,RO,AZ,VE,CR,RS='#ffc83c','#b0701c','#d8343c','#2a7ad8','#2aa878','#fff4dc','#ff7ab0'
def templete(col):
    c=bk(0,.58,.170);G=[];Q=[];sqr=lambda r,z,k=.0:[c+V3(x*r,y*r*.72,z+k*(abs(x)*abs(y))) for x,y in((-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0))]
    def bloque(L,cs):
        V=np.vstack([sqr(*q) for q in L]+[[c+[0,0,L[0][1]]],[c+[0,0,L[-1][1]]]]);n=len(L);F=[(j*8+i,j*8+(i+1)%8,(j+1)*8+(i+1)%8,(j+1)*8+i) for j in range(n-1) for i in range(8)]+[((i+1)%8,i,n*8) for i in range(8)]+[((n-1)*8+i,(n-1)*8+(i+1)%8,n*8+1) for i in range(8)];return V,F,np.vstack([np.repeat(np.array([hx(q) for q in cs]),8,0),[hx(cs[0])],[hx(cs[-1])]])
    G.append(bloque([(.205,-.145),(.215,-.135),(.215,-.110),(.180,-.105),(.180,-.080)],[ON,RO,RO,OR,OR]))
    for x in(-1,1):
        for y in(-1,1): p=c+V3(x*.140,y*.100,0);G.append((*tub([p+[0,0,-.085],p+[0,0,-.060],p+[0,0,-.055],p+[0,0,.085],p+[0,0,.090],p+[0,0,.110]],[.022,.022,.0145,.0145,.022,.022],12),[OR]*0 or RO))
    G.append(bloque([(.170,.105),(.170,.125)],[OR,OR]));G.append(bloque([(.285,.120,.050),(.275,.140,.045),(.170,.185),(.110,.215)],[OR,AZ,AZ,OR]));G.append(bloque([(.190,.215,.040),(.180,.232,.036),(.095,.275),(.040,.300)],[OR,RO,RO,OR]));Q=[torno(c+[0,0,.295],[(.030,.0),(.042,.020),(.034,.045),(.012,.060),(.018,.075),(.010,.095),(0,.130)],m=16,cols=[OR]*7)]
    for x in(-1,1):
        for y in(-1,1): e=c+V3(x*.283,y*.205,.170);Q.append((*tub(spl([e+V3(-x*.03,-y*.02,-.01),e,e+V3(x*.018,y*.012,.035)],8),lambda t:.0095*(1-t)+.001,7),OR));Q.append((*tub([e+[0,0,-.0],e+[0,0,-.030]],.0025,5),OR));Q.append(torno(e+[0,0,-.055],[(.0165,.0),(.0145,.014),(.006,.026)],m=10,cols=[OR]*3))
    pon('Templete',*une(G),'coraza',ESP,imp=1.5);pon('RemateTemplete',*une(Q),'metal',ESP);b=c+[0,0,.035];pon('CampanaTemplo',*une([torno(b,[(.046,-.050),(.050,-.042),(.038,-.010),(.034,.020),(.020,.036),(0,.042)],m=20,cols=[ON,OR,OR,OR,OR,OR]),(*tub([b+[0,0,.04],b+[0,0,.075]],.006,6),RO),(*bola(b+[0,0,-.055],.0125,8,11),ON)]),'metal',ESP);G=[]
    for e in(1,-1):   # guirnaldas de cempasuchil... de calendulas
        for i in range(17): t=-1+2*i/16;p=c+V3(t*.165,e*.128,.095-.045*(1-t*t)*1.6+0);G.append((*bola(p,(.0170,.0140,.0170),6,9),['#ff9a2a','#ffd84a',RS][i%3]))
    for i in range(6): p=c+V3(-.15+.06*i,-.0+.158,-.095);G.append((*bola(p,(.022,.018,.016),6,9),['#ff9a2a',RS,'#ffffff'][i%3]))
    pon('Guirnaldas',*une(G),'tela',ESP)
PARTES=[templete]
PEGA=.05
