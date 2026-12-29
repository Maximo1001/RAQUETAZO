from kit import *
# Doble o Nada: abanico de naipes gigantes, caja sorpresa que se le abre sola y bolas de malabares en orbita.
import sys
TOPE=13000;CARISMA={'cab':1.14,'mano':1.16,'pie':1.18}
RO,AZ,AM,CR,NE='#2a58d8','#e03038','#ffc83a','#fff4e0','#1c1630'
def naipes(col):
    c=bk(0,.40,.150);G=[]
    for i in range(7):
        a=radians(-72+24*i);d=V3(sin(a),0,cos(a));x=V3(cos(a),0,-sin(a));n=V3(0,1,0);p=c+d*.36+n*(.007*i);R=np.stack([x,d,n],1);w,h=.076,.112;P=[(-w+.014,-h),(w-.014,-h),(w,-h+.014),(w,h-.014),(w-.014,h),(-w+.014,h),(-w,h-.014),(-w,-h+.014)];G+=lamina(P,p,R,.0028,CR,[RO,AZ][i%2],.0052);k=i%4;cc=RO if k%2 else NE
        for e in(1,-1):   # palo grande por las dos caras
            q=p+n*e*.0055;S={0:[(0,.052),(.040,.0),(.036,-.022),(.012,-.022),(.016,-.044),(-.016,-.044),(-.012,-.022),(-.036,-.022),(-.040,.0)],1:[(0,-.048),(.040,.004),(.040,.028),(.022,.040),(0,.026),(-.022,.040),(-.040,.028),(-.040,.004)],2:[(0,.050),(.018,.036),(.016,.016),(.040,.010),(.040,-.014),(.014,-.016),(.014,-.044),(-.014,-.044),(-.014,-.016),(-.040,-.014),(-.040,.010),(-.016,.016),(-.018,.036)],3:[(0,.052),(.034,0),(0,-.052),(-.034,0)]}[k];G+=lamina(S,q,R,.0022,cc)
            for u in(1,-1): G+=lamina([(0,.012),(.010,0),(0,-.012),(-.010,0)],q+x*u*.054+d*u*.086,R,.0022,cc)
    pon('Naipes',*une(G),'coraza',ESP,imp=1.7);pon('PomoNaipes',*une([(*bola(c+[0,.03,0],(.050,.040,.050),12,18),AM)]),'metal',ESP)
def sorpresa(col):
    y,zc,L=medidas();p=V3(.258,y+.040,zc-.040);W=cadena('sorp','pelvis',[p+[-.02,0,.10],p+[0,0,.03],p+[0,0,-.08]],r=.06,g=7,k=9,kf=.45,d=.88,c=64);v=Vol(p-.11,p+.11,.0050);v.mas(v.caja(p+[0,0,-.03],(.050,.050,.044),.007));V,F=v.malla(1);q=V-p;C=np.where(((np.floor(q[:,0]/.026)+np.floor(q[:,1]/.026)+np.floor(q[:,2]/.026))%2>0)[:,None],hx(RO),hx(AZ));C[np.abs(q[:,2]-.010)<.006]=hx(AM);C[np.abs(q[:,2]+.070)<.006]=hx(AM);pon('CajaSorpresa',V,F,C,'coraza',W,imp=1.2);t=np.linspace(0,1,70);P=p+np.stack([np.cos(t*28)*.022+.020*t*t,np.sin(t*28)*.022,.012+.075*t],1);G=[(*tub(P,.0048,6),'#d8dcf0')];h=P[-1]+[0,0,.028];G.append((*bola(h,(.028,)*3,12,16),CR));G.append((*bola(h+[0,-.028,-.002],.0085,7,10),RO))
    for s in(1,-1): G.append((*bola(h+[s*.0105,-.0245,.009],.0048,6,8),NE));G.append((*tub(spl([h+[s*.008,0,.022],h+[s*.036,0,.046],h+[s*.056,0,.018]],9),lambda t:.0135*(1-t*.7),8),RO if s>0 else AZ));G.append((*bola(h+[s*.058,0,.012],.0078,6,9),AM))
    pon('Bufoncillo',*une(G),'coraza',W,imp=1.3)
def bolas(col):
    o=CFG['O'];c=V3(0,hue('spine01',0)[1]+.215,o[2]-.02);G=[]
    for i in range(5): a=radians(-104+52*i);p=c+V3(sin(a)*.47,0,cos(a)*.46);V,F=bola(p,(.040,)*3,14,24);t=np.arctan2(V[:,1]-p[1],V[:,0]-p[0]);G.append((V,F,np.where((np.floor((t+pi)/(pi/3)+1e-4)%2>0)[:,None],hx([RO,AZ,AM,RO,AZ][i]),hx(CR))))
    pon('Malabares',*une(G),'coraza',{'spine02':1},imp=1.3)
PARTES=[naipes,sorpresa,bolas]
