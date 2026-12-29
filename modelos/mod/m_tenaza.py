from kit import *
# Media Vuelta y Al Ataque: estandartes de guerra que ondean a la espalda y percebes de mil batallas.
QUITA=('globo','iris','pup','brilloO','parpado','pest');TOPE=14000;CARISMA={'cab':1.22,'baja':.012,'pecho':[1.18,1.14],'tripa':[1.08,1.08],'brazo':1.10,'mano':1.18,'pie':1.18}
RO,OR,AZ,CR,NE='#d83028','#f4c04a','#1c3a8c','#fff2d8','#1a1830'
def cara(col): Q=mirada(('#fff2cc','#ffc88a'),('#ffc83a','#c8341c'),'#140a10',(17,46),0,pal('#6a1c18','#a83024','#e0502c','#ff8a58','#ffc49a'),(.34,.34),(20,20),-.40,'#4a1014',1.04,.38,-.03)
def estandartes(col):
    for j,(s,cc,c2) in enumerate(((1,RO,CR),(-1,AZ,OR))):
        b=bk(s*.150,.52,.215);d=nor(V3(s*.10,.05,1));t=b+d*.80;n='LR'[j];pon('Asta.'+n,*une([(*tub([b-d*.05,t],.0110,9),NE),(*tub([t-d*.012,t-d*.012+V3(s*.235,.02,.0)],.0080,8),NE),(*bola(t+d*.012,.0195,9,13),OR),(*bola(t-d*.012+V3(s*.240,.02,.0),.0125,8,11),OR)]),'metal',ESP);f=lambda u,v:t-d*(.018+.52*v)+V3(s*(.010+.220*u),.02*u+.018*sin(v*7+u*3)*v,0);W=cads('est'+n,'spine02',f,(.25,.75),4,k=9,g=3,d=.92,c=0) if 0 else cadena('est'+n,'spine02',[f(.5,v) for v in(0,.25,.5,.75,1)],r=.03,g=2,k=7,d=.93,c=0);V,F,u,v,ca=malla2(f,31,45,.005);C=np.tile(hx(cc),(len(V),1));x=(u-.5)*.22;z=(v-.36)*.52
        if j==0:   # sol rojo con ola
            d_=np.hypot(x,z);C[d_<.072]=hx(c2);w=.012*np.sin(x*70);C[(d_<.072)&(z>.012+w)]=hx(AZ);C[(d_<.072)&(np.abs(z-.012-w)<.007)]=hx(OR)
        else:   # pinza dorada
            d_=np.hypot(x,z);a=np.arctan2(z,x);C[(d_<.076)&(d_>.034)&(np.abs(a+pi/2)>.42)]=hx(c2);C[(np.abs(x)<.018)&(z>.05)&(z<.115)]=hx(c2)
        for q in range(3): C[(np.abs(z-.175-.032*q)<.0085)&(np.abs(x)<.070-.018*q)]=hx(c2)
        C[(u<.05)|(u>.95)|(v<.022)|(v>.978)]=hx(c2);pon('Estandarte.'+n,V,F,C,'tela',W,imp=1.5)
def percebes(col):
    for s,n in((1,'L'),(-1,'R')):
        a=hue('upperarm01.'+n,0);B={'upperarm01.'+n:.6,'shoulder01.'+n:.4};G=[];r=rs(7+s)
        for i in range(6): p=a+V3(s*(.01+.05*r.rand()),-.05+.09*r.rand(),.090+.012*r.rand());k=.6+.6*r.rand();d=nor(V3(s*.4*r.rand(),(r.rand()-.5),1.2));V,F,_=torno(p,[(.024*k,-.012),(.021*k,.014*k),(.0125*k,.034*k),(.0085*k,.034*k),(.006*k,.020*k)],base(d),12);k_=np.repeat(np.arange(5),12);q=np.tile(np.arange(12),5);C=np.where((q%2>0)[:,None],hx('#f4ecf8'),hx('#b0a0c8'));C[k_>=3]=hx('#4a2c4a');G.append((V,F,C))
        pon('Percebes.'+n,*une(G),'cuerno',B)
PARTES=[cara,estandartes,percebes]
PEGA=.05
