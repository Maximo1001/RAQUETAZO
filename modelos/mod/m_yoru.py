from kit import *
# Sombra de Tejado: media mascara lacada con colmillos, mirada de cuchilla y un shuriken gigante plegado a la espalda.
QUITA=OJOS;TOPE=13000;CARISMA={'cab':1.36,'ojo':1.0,'baja':.012,'pecho':1.04,'tripa':1.0,'brazo':1.06,'mano':1.14,'pie':1.10}
NE=pal('#0c0a18','#1c182e','#322c4c','#504872','#8880b0');RO,OR,AC,BL='#e02c3c','#f0c04a','#c8d4e8','#fff4e4'
def cara(col):
    Q=mirada(('#f0ffb0','#b0e04a'),('#f0ff4a','#4aa82a'),'#080610',(14,50),1,pal('#141024','#241e3a','#3a3258','#5a5080','#8c84b4'),(.40,.40),(24,24),-.36,'#0c0a18',1.12,.42,-.02)
    a=(Q['L'][0]+Q['R'][0])/2;r=Q['L'][1]
    for s,n in((1,'L'),(-1,'R')): c,_=Q[n];pon('MarcaRoja.'+n,*tub(spl([c+[s*r*1.25,-r*.05,r*.35],c+[s*r*1.75,r*.55,r*.80],c+[s*r*2.1,r*1.2,r*1.35]],12),lambda t:r*.17*sin(pi*(.08+.86*t)),8),RO,'cuero','head')
def shuriken(col):
    c=bk(0,.62,.175);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1)@rot(0,0,20);G=[];Q=[]
    for i in range(4):
        t=pi/2*i;d=R[:,0]*cos(t)+R[:,1]*sin(t);x=-R[:,0]*sin(t)+R[:,1]*cos(t);L=.350;P=[(0,-.040),(.10,-.046),(L*.72,-.030),(L,.070),(L*.60,.052),(.09,.046),(0,.040)];n=R[:,2];A=np.array([c+d*a+x*b for a,b in P]);M=np.array([c+d*a+x*b*.25+(x*.045 if a>L*.9 else 0) for a,b in P]);V=np.vstack([A,[c+n*.018,c+d*.17+n*.016+x*.004,c+d*L*.8+x*.028+n*.009],[c-n*.018,c+d*.17-n*.016+x*.004,c+d*L*.8+x*.028-n*.009]]);F=[]
        for o,rv in((7,0),(10,1)):
            for (p,q,k) in((0,1,(o,o+1)),(1,2,(o+1,o+2)),(2,3,(o+2,)),(3,4,(o+2,)),(4,5,(o+2,o+1)),(5,6,(o+1,o))):
                f=[p,q]+list(k[::-1]);F.append(tuple(f[::-1] if rv else f))
        C=np.tile(hx(AC),(len(V),1));C[7:]=hx('#5a6484');C[[2,3,4]]=hx('#ffffff');G.append((V,F,C));Q.append((*tub([c+d*.06+n*.020,c+d*.19+n*.018],.0055,6),RO));Q.append((*tub([c+d*.06-n*.020,c+d*.19-n*.018],.0055,6),RO))
    pon('GranShuriken',*une(G),'metal',ESP,imp=1.5);Q+=[(*aro(c,R,.052,.0145,26,9),'#2a2440'),(*aro(c,R,.036,.0060,22,7),OR)];pon('NucleoShuriken',*une(Q),'metal',ESP,imp=1.2)
def luna(col):
    # linterna de papel con luna, colgada de la faja
    y,zc,L=medidas();p=V3(.226,y+.03,zc-.04);W=cadena('lint','pelvis',[p+[-.01,0,.07],p,p+[0,0,-.13]],r=.05,g=8,k=8,kf=.4,d=.9,c=64);c=p+[0,0,-.055];V,F,_=torno(c,[(.030,.056)]+[(.046+.0035*(j%2),.045-.0100*j) for j in range(10)]+[(.030,-.056)],m=20);a=np.arctan2(V[:,1]-c[1],V[:,0]-c[0]);z=(V[:,2]-c[2])/.05;C=np.tile(hx('#ffd87a'),(len(V),1));u=((a-0+pi)%(2*pi)-pi)*.95;d=np.hypot(u,z);C[(d<.62)&(np.hypot(u-.30,z-.18)>.55)]=hx(RO);pon('Linterna',V,F,C,'luz',W,imp=1.5);pon('TapaLinterna',*une([(*tub([c+[0,0,.054],c+[0,0,.066]],[.032,.026],16),'#1c182e'),(*tub([c+[0,0,-.066],c+[0,0,-.054]],[.026,.032],16),'#1c182e'),(*tub([p+[-.01,0,.07],c+[0,0,.066]],.0035,5),RO),(*tub([c+[0,0,-.066],c+[0,0,-.085],c+[0,0,-.125]],[.004,.011,.013],9),RO)]),'coraza',W)
PARTES=[cara,shuriken,luna]
PEGA=.06
