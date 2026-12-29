from kit import *
# La Viuda del Volcan: mantilla de luto que aun arde por el bajo y cuatro brazos de humo... no: un quitasol de encaje negro consumiendose.
TOPE=15000;CARISMA={'cab':1.09,'mano':1.08,'pie':1.03}
NE,N2,VI,RO,LA,L2,OR='#17101c','#33203a','#5a2a5c','#a81c38','#ff6a1c','#ffd45a','#e8a83c'
def mantilla(col):
    o=CFG['O'];y=hue('spine01',0)[1]
    def f(u,v): a=radians(76+208*u);h=min(1,v*3.2);r=.205+.05*h+.235*v**1.3;w=(.004+.022*v)*sin(u*pi*13+.6*sin(u*7));al=.060*abs(sin(u*pi*13))*(v>.93)*(v-.93)/.07;return V3(sin(a)*(r+w),y+.050-cos(a)*(r*.92+w)+.10*v*max(0,-cos(a)),o[2]+.255-1.30*v-al+.05*sin(u*pi)*(1-h))
    def fc(u,v,ca,V):
        C=mix(hx(NE),hx(N2),np.clip(.5+.5*np.sin(u*pi*26),0,1));r=rs(3)
        for _ in range(26):   # rosas de encaje y quemaduras
            a,b=r.rand(),.25+.62*r.rand();d=np.hypot((u-a)*3.4,(v-b)*2.6);t=np.arctan2(v-b,(u-a)*1.3);C[(d<.085+.022*np.cos(t*5))&(d>.060+.018*np.cos(t*5))]=hx(VI);C[d<.022]=hx(VI)
        q=.905+.035*np.sin(u*41)+.022*np.sin(u*97);C[v>q-.055]=hx('#5a1420');C[v>q-.026]=hx(RO);C[v>q]=hx(LA);C[v>q+.045]=hx(L2);C[ca==1]=mix(hx('#3a1424'),hx(RO),np.clip(v*1.4-.6,0,1))[ca==1];return C
    capa('mant',f,(.07,.27,.5,.73,.93),113,34,fc,'spine01',5,.007,n='Mantilla',c=2|32|64,k=8,g=5);r=rs(6);G=[]
    for i in range(16): u=r.rand();p=np.array(f(u,1.02+.02*r.rand()))+V3(0,0,-.01);k=.010+.010*r.rand();G+=llama(p,.055+.04*r.rand(),k,(LA,'#ff9a2a',L2),i)[:4]
    pon('BajoArde',*une(G),'luz',('cads',['mant0_','mant1_','mant2_','mant3_','mant4_']))
def peineta(col):
    o=CFG['O'];c=o+V3(0,.110,.300);R=np.stack([V3(1,0,0),nor(V3(0,.18,1)),nor(V3(0,-1,.18))],1);G=[]
    for k,(r,g) in enumerate(((.205,.0085),(.150,.0060),(.092,.0055))): G.append((*tub([c+R[:,0]*sin(t)*r+R[:,1]*cos(t)*r*1.02 for t in np.linspace(-1.35,1.35,40)],g,8),['#c8402c','#e8783c','#c8402c'][k]))
    for i in range(13): t=-1.30+2.6*i/12;d=R[:,0]*sin(t)+R[:,1]*cos(t)*1.02;G.append((*tub([c+d*.03,c+d*.205],.0044,6),'#a82c28'));G.append((*bola(c+d*.226,(.017,.009,.017),8,12),'#ff9a4c' if i%2 else '#e8583c'))
    for i in range(6): t=-1.08+2.16*i/5;d=R[:,0]*sin(t)+R[:,1]*cos(t);G.append((*aro(c+d*.178,R,.020,.0050,18,6),'#ff9a4c'))
    pon('Peineta',*une(G),'coraza','head',imp=1.4)
def incensario(col):
    y,zc,L=medidas();p=V3(-.245,y-.045,zc-.080);W=cadena('ince','pelvis',[p+[.03,.02,.16],p+[0,0,.07],p+[0,0,-.06]],r=.04,g=7,k=7,kf=.4,d=.92,c=64);G=[torno(p,[(0,-.058),(.026,-.050),(.046,-.020),(.044,.004),(.050,.008)],m=20,cols=[N2,N2,NE,N2,OR]),torno(p,[(.046,.012),(.038,.034),(.018,.052),(.010,.056),(.010,.070),(0,.074)],m=20,cols=[OR,NE,N2,OR,OR,OR])]+[(*tub(spl([p+V3(cos(a)*.046,sin(a)*.046,.010),p+[.03,.02,.160]],8),.0036,5),OR) for a in(0,2.1,4.2)];pon('Volcancito',*une(G),'metal',W);pon('BrasaIncienso',*une([(*bola(p+V3(cos(a)*.040,sin(a)*.040,.028),.0085,6,9),L2) for a in np.linspace(0,2*pi,7)[:-1]]+llama(p+[0,0,.070],.060,.012,(LA,'#ff9a2a',L2),3)),'luz',W)
PARTES=[mantilla,peineta,incensario]
