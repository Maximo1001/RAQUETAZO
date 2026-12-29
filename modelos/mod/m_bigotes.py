from kit import *
# Queso y Gloria: armadura el triple de grande que el; lanza de justa con pendon y reactores de chimenea a la espalda.
QUITA=OJOS;TOPE=14000;CARISMA={'cab':1.12,'baja':.006,'pecho':[1.20,1.16],'tripa':[1.06,1.06],'brazo':1.20,'mano':1.28,'pierna':1.10,'pie':1.24}
AC=pal('#2c3454','#566488','#94a4c4','#d0dcf0','#ffffff');RO,OR,AZ,AM='#d83038','#f0b83c','#2450b8','#ffd24a'
def cara(col):
    Q=mirada(('#ffffff','#e8e0f0'),('#8a5a34','#3a2014'),'#140c10',(22,50),0,pal('#7a4e30','#a87448','#cf9c68','#ecc494','#fff0d0'),(.55,.55),(10,10),-.74,'#5a341c',.98,.42)
    for s,n in((1,'L'),(-1,'R')): c,r=Q[n];ceja(n,[c+[-s*r*.6,-r*.75,r*1.00],c+[s*r*.4,-r*.85,r*1.50],c+[s*r*1.4,-r*.2,r*1.70]],r*.26,'#5a341c','pelo',.8)
def lanza(col):
    c=bk(-.02,.62,.175);d=nor(V3(.42,.06,1));b,t=c-d*.44,c+d*.78;R=base(d);n=60;P=[b+(t-b)*q for q in np.linspace(0,1,n)];rr=np.interp(np.linspace(0,1,n),[0,.02,.12,.13,.20,.24,.27,.98,1],[.018,.024,.016,.014,.014,.030,.036,.013,.001]);V,F=tub(P,lambda q:float(np.interp(q,np.linspace(0,1,n),rr)),14);k=np.clip(((V-b)@d)/np.linalg.norm(t-b),0,1);a=np.arctan2((V-b)@R[:,1],(V-b)@R[:,0]);C=np.where((np.sin(a+k*42)>0)[:,None],hx(RO),hx('#fff4e0'));C[k<.24]=hx('#7a4a2a');C[k>.93]=AC[3];pon('Lanza',V,F,C,'coraza',ESP,imp=1.3);g=b+(t-b)*.235;pon('GuardaLanza',*une([torno(g,[(.030,-.03),(.082,.0),(.088,.010),(.050,.030),(.034,.055)],R,28,cols=[OR,OR,AC[3],AC[2],OR])]),'metal',ESP);e=b+(t-b)*.90;f=lambda u,v:e-d*(.0+.155*v*(1-.55*u))-d*.040*u+V3(-.30*u,.03*u+.018*sin(u*8),0);W=cadena('pend','spine02',[f(u,.5) for u in(0,.33,.66,1)],r=.03,g=2,k=6,d=.93,c=0);V,F,u,v,ca=malla2(f,33,17,.005);C=np.tile(hx(AZ),(len(V),1));x,z=(u-.30)*.30,(v-.5)*.15;C[(z<.036)&(z>-.036+np.abs(x)*0)&(x>-.045)&(x<.045)&(z>-.036+(x+.045)*.55)]=hx(AM)
    for a_,b_ in((-.018,.018),(.018,.022),(-.004,-.004)): C[np.hypot(x-a_,z-b_)<.0085]=hx('#d8941c')
    C[(v<.09)|(v>.91)|(u>.96)]=hx(OR);pon('Pendon',V,F,C,'tela',W,imp=1.4)
def reactores(col):
    G=[];Q=[]
    for s in(1,-1):
        p=bk(s*.150,.52,.130);d=nor(V3(s*.18,.30,1));R=base(d);G.append(torno(p,[(.040,-.16),(.056,-.13),(.058,.02),(.046,.05),(.036,.07),(.036,.17),(.050,.18),(.050,.205),(.036,.205),(.030,.16)],R,22,cols=[AC[1],AC[2],AC[3],OR,AC[1],AC[1],OR,OR,'#1c1c2c','#1c1c2c']));Q+=nube(p+d*.27,(.024,.024,.045),6,.030,3+s,('#a8b0c8','#ffffff'))
        for z in(-.10,-.05,.0): G.append((*aro(p+d*z,R,.0580,.0062,22,7),OR))
        for i in range(6): t=2*pi*i/6;G.append((*bola(p-d*.145+(R[:,0]*cos(t)+R[:,1]*sin(t))*.052,.0070,6,8),OR))
    pon('Reactores',*une(G),'metal',ESP,imp=1.3);pon('HumoReactor',*une(Q),'pelo',ESP)
PARTES=[cara,lanza,reactores]
