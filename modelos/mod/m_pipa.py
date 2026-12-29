from kit import *
# Pipa Pro: trineo-cohete casero, mochila de pez peluche y radiocasete a todo volumen.
QUITA=OJOS;TOPE=15000;CARISMA={'cab':1.48,'ojo':1.0,'baja':.022,'pecho':[1.14,1.14],'tripa':[1.22,1.22],'brazo':1.10,'mano':1.22,'pierna':1.0,'pie':1.32}
NE,RS,CI,AM,NA='#1c2038','#ff4a8c','#3ae0e8','#ffd83a','#ff8a2a'
def cara(col):
    Q=mirada(('#ffffff','#cfe0f4'),('#5ae0ff','#1c5ad8'),'#0c1230',(24,56),0,pal('#141a34','#22305c','#34498a','#5470b8','#8aa8e0'),(.10,.10),(10,10),-.58,'#0c1230',1.10,.40)
    for s,n in((1,'L'),(-1,'R')): c,r=Q[n];ceja(n,[c+[-s*r*.75,-r*.75,r*1.20],c+[s*r*.3,-r*.9,r*1.62],c+[s*r*1.35,-r*.2,r*1.55]],r*.30,NE,'coraza',.8);pon('Rubor.'+n,*une([(*bola(c+V3(s*r*.95,-r*.35,-r*1.35),(r*.42,r*.14,r*.26),8,12),'#ff9ab0')]),'tela','head')
def pez(col):
    c=bk(-.02,.86,.150);R=rot(0,0,0);v=Vol(c+[-.20,-.13,-.24],c+[.20,.13,.27],.0062);v.mas(v.ell(c+[0,0,.02],(.112,.086,.165)));v.mas(v.tubo([c+[0,0,-.10],c+[0,.0,-.175]],[.045,.024]),.03);V,F=v.malla();N=nrm(V,F);q=V-c;t=np.clip((q[:,2]+.17)/.34,0,1);C=mix(hx('#2a9ad8'),hx('#7af0ff'),t);C=mix(C,hx('#ffffff'),np.clip((q[:,2]-.110)*60,0,1));e=np.abs(((q[:,2]*26+.5*np.abs(((q[:,0]*22)%1)-.5)*2)%1)-.5);C[(e<.07)&(q[:,2]<.09)&(q[:,2]>-.11)]=hx('#1c70b0');C[np.abs(q[:,2]-.112)<.006]=hx(NE);pon('PezMochila',V,F,C,'tela',ESP,imp=1.5);G=[]
    for s in(1,-1):
        G+=lamina([(0,.03),(.090,.055),(.075,.0),(.095,-.045),(0,-.03)],c+V3(s*.100,0,.02),np.stack([V3(s,0,0),V3(0,0,1),V3(0,-s,0)],1),.010,AM,NA,.007);p=c+V3(s*.062,.066,.150);G.append((*bola(p,(.030,.016,.030),10,16),'#ffffff'));G.append((*bola(p+[0,.012,0],(.016,.010,.018),8,12),NE));G.append((*bola(p+[.006,.021,.006],.0055,6,8),'#ffffff'))
    G+=lamina([(0,.0),(.105,-.070),(.050,-.075),(0,-.050),(-.050,-.075),(-.105,-.070)],c+[0,.0,-.165],TRASERO,.010,AM,NA,.007);G+=lamina([(0,.10),(.075,.05),(.080,-.03),(0,-.09)],c+[0,.078,.02],np.stack([V3(0,1,0),V3(0,0,1),V3(1,0,0)],1),.009,RS,'#ffffff',.006);G.append((*tub(spl([c+[-.055,.060,.205],c+[0,.085,.180],c+[.055,.060,.205]],12),.0060,7),NE));pon('AletasPez',*une(G),'tela',ESP,imp=1.3);pon('CintasPez',*une(correas_esp(RS,.12,.016)),'cuero',ESP)
def radio(col):
    y,zc,L=medidas();p=V3(-.272,y+.010,zc-.060);W=cadena('radi','pelvis',[p+[.04,0,.13],p+[0,0,.05],p+[0,0,-.07]],r=.07,g=7,k=9,kf=.45,d=.88,c=64);R=rot(0,0,-62);v=Vol(p-.13,p+.13,.0052);v.mas(v.caja(p,(.088,.030,.052),.010,R));V,F=v.malla(1);u=(V-p)@R;C=np.tile(hx(RS),(len(V),1));C[u[:,2]>.030]=hx(NE);C[(np.abs(u[:,0])<.026)&(np.abs(u[:,2]+.004)<.018)]=hx(AM);pon('Radio',V,F,C,'coraza',W,imp=1.3);G=[]
    for s in(1,-1):
        Q=R@np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1);V,F,_=torno(p+R@V3(s*.055,-.030,-.008),[(.030,-.002),(.030,.006),(.025,.008),(.022,.002),(.010,-.002),(0,.008)],Q,20);G.append((V,F,np.repeat(np.array([hx(q) for q in(CI,CI,'#ffffff',NE,NE,AM)]),20,0)))
    G.append((*tub(spl([p+R@V3(-.080,0,.050),p+R@V3(-.070,0,.092),p+R@V3(.070,0,.092),p+R@V3(.080,0,.050)],14),.0070,7),'#c8d0e8'));G.append((*tub([p+R@V3(.070,.010,.05),p+R@V3(.120,.010,.140)],.0030,6),'#c8d0e8'));pon('AltavocesRadio',*une(G),'metal',W);pon('LucesRadio',*une([(*tub([p+R@V3(-.05+.02*i,-.031,.034),p+R@V3(-.05+.02*i,-.031,.034+.004+.010*(i%3))],.0055,5),['#6af05a',AM,RS][i%3]) for i in range(6)]),'luz',W)
PARTES=[cara,pez,radio]
