from kit import *
# Puno de Montana: nueve esferas de piedra flotan tras el, y la piel del tigre que le enseno a pelear.
TOPE=14000;CARISMA={'cab':1.16,'baja':.020,'pecho':[1.24,1.18],'tripa':[1.08,1.08],'brazo':1.28,'mano':1.34,'pierna':1.12,'pie':1.22}
NA,NE,OR,CR,RO='#f08a2c','#1c1420','#ffc83a','#fff2d8','#d82c2c'
def esferas(col):
    c=bk(0,.82,.130);G=[];Q=[]
    for i in range(9):
        a=radians(-124+31*i);p=c+V3(sin(a)*.43,0,cos(a)*.43);k=.062+.012*(i==4);V,F=bola(p,(k,)*3,18,26);N=nrm(V,F);V=V+N*(.0035*ruido(V,26,i))[:,None];q=(V-p)/k;C=mix(hx('#5a5468'),hx('#c8c0d0'),np.clip(N[:,2]*.6+.45+.18*ruido(V,22,i),0,1));t=np.arctan2(q[:,2],q[:,0]);r=np.hypot(q[:,0],q[:,2]);m=(np.abs(r-.62)<.075)|((np.abs(np.sin(t*2+i))<.16)&(r<.56)&(r>.16))|(r<.13);C[m]=hx(OR);G.append((V,F,C));Q.append((*bola(p,(k*.32,k*1.03,k*.32),8,12),OR))
    pon('EsferasPiedra',*une(G),'cuerno',ESP,imp=1.7);pon('CuerdaEsferas',*une([(*tub([c+V3(sin(a)*.43,0,cos(a)*.43) for a in np.linspace(radians(-124),radians(124),60)],.0105,8),RO)]),'tela',ESP)
def tigre(col):
    o=CFG['O'];y=hue('spine01',0)[1]
    def f(u,v): a=radians(70+220*u);r=.250+.17*v**1.2;w=.012*v*sin(u*pi*8);return V3(sin(a)*(r+w),y+.050-cos(a)*(r*.86+w)+.07*v*max(0,-cos(a)),o[2]+.02-(.86+.10*sin(u*pi)+.07*abs(sin(u*pi*3)))*v)
    def fc(u,v,ca,V):
        C=mix(hx('#ffb04a'),hx(NA),np.clip(1-abs(u-.5)*2.2,0,1));x=np.abs(u-.5)*2;z=(v*8.5-.9*x+.35*np.sin(x*9+v*20))%1;w=.20*np.clip(1.15-x,.25,1)*np.clip(x*7,0,1);C[(z<w)|((z>.5)&(z<.5+w*.7)&(x<.6))]=hx(NE);C[x>.93]=hx(CR);C[v>.965]=hx(CR);C[ca==1]=mix(hx('#7a1c1c'),hx('#c83a2c'),v)[ca==1];return C
    capa('tigr',f,(.12,.37,.63,.88),113,34,fc,'spine01',5,.010,n='PielTigre',c=2|32|64,k=10,g=6,mat='pelo')
def cola(col):
    y,zc,L=medidas();b=V3(0,y+.12,zc-.02);P=spl([b,b+[.04,.16,-.10],b+[.16,.26,-.12],b+[.26,.27,.06],b+[.24,.24,.22]],36);W=cadena('cola','pelvis',P[[2,10,18,27,35]],r=.03,g=2,k=14,d=.9);V,F=tub(P,lambda t:.0245*(1-.25*t),11);t=np.repeat(np.linspace(0,1,36),11);C=np.where((np.sin(t*58)>.25)[:,None],hx(NE),hx(NA));C[t>.90]=hx(NE);C=np.vstack([C,np.tile(hx(NE),(max(0,len(V)-len(C)),1))])[:len(V)];pon('ColaTigre',V,F,C,'pelo',W)
PARTES=[esferas,tigre]
