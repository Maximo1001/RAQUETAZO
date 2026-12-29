from kit import *
# Hoja de Oro: alas de hojas de otono traslucidas y un corzo dormido... un petirrojo; petalos que la siguen.
TOPE=14000;CARISMA={'cab':1.09,'mano':1.08,'pie':1.06}
V1,V2,OR,O2,NA,BL,RS='#2a7a3c','#7ac84a','#ffd24a','#fff0a0','#ff9a3a','#ffffff','#ffa0c8'
def alas(col):
    for s,n in((1,'L'),(-1,'R')):
        c=bk(s*.030,.72,.060);G=[];K=[]
        for k,(a,l,w,ca,cb) in enumerate(((22,.66,.115,NA,OR),(50,.72,.135,OR,O2),(82,.58,.115,V2,O2),(112,.44,.095,V1,V2),(138,.30,.070,V1,V2))):
            a=radians(a);d=nor(V3(s*sin(a),.14,cos(a)));n_=nor(V3(-s*.15,1,0)-d*d[1]*0);n_=nor(n_-d*(n_@d));x=np.cross(d,n_);b=c+d*.05+n_*.007*k;nu,nv=17,25;V=[];C=[]
            for j in range(nv):
                t=j/(nv-1);W=w*sin(pi*min(1,t*.92+.08))**.7*(1+.10*sin(t*pi*9))
                for i in range(nu): u=-1+2*i/(nu-1);V.append(b+d*(l*(t+.07*(1-abs(u))*t))+x*u*W+n_*(.025*u*u+.05*t*t));h=abs(u);ner=(abs((t*7.5-h*1.6)%1-.5)>.42)or h<.07;C.append(hx(BL) if ner and t<.93 else mix(hx(ca),hx(cb),np.clip(.15+.75*t+.25*h,0,1)))
            V=np.array(V);m=len(V);F=[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)];V=np.vstack([V+n_*.003,V-n_*.003]);F=F+[tuple(z+m for z in q[::-1]) for q in F];G.append((V,F,np.vstack([C,C])));K.append((*tub([c,b+d*.03],.0062,6),'#7a4a28'));K.append((*bola(b+d*l*1.065,(.0095,)*3,7,10),O2))
        pon('AlaHoja.'+n,*une(G),'tela',ESP,imp=1.7);pon('NervioHoja.'+n,*une(K),'cuerno',ESP)
def petalos(col):
    o=CFG['O'];c=V3(0,hue('spine01',0)[1],o[2]-.25);r=rs(8);G=[]
    for i in range(16): a=2*pi*i/16+.4*r.rand();p=c+V3(sin(a)*(.42+.10*r.rand()),-cos(a)*.34,-.28+.80*i/16);d=nor(r.randn(3));n_=nor(np.cross(d,r.randn(3)));G.append(pluma(p,d,n_,.050,.018,[RS,OR,V2][i%3],[BL,O2,'#e0ffb0'][i%3],None,.02,6))
    pon('PetalosVuelo',*une(G),'tela',{'spine03':1},imp=1.2)
def petirrojo(col):
    a=hue('upperarm01.R',0)+V3(-.010,-.010,.092);B={'upperarm01.R':.6,'shoulder01.R':.4};v=Vol(a-.09,a+.09,.0036);v.mas(v.ell(a,(.031,.037,.032)));v.mas(v.ell(a+[0,-.014,.034],(.024,.025,.022)),.016);v.mas(v.tubo([a+[0,.03,.0],a+[0,.066,.012]],[.011,.007]),.008);V,F=v.malla();N=nrm(V,F);q=V-a;C=mix(hx('#7a5a3c'),hx('#c8a474'),np.clip(N[:,2]*.6+.5,0,1));C[(q[:,1]<-.010)&(q[:,2]<.044)&(q[:,2]>-.016)]=hx('#ff6a2a');C[(q[:,1]<.005)&(q[:,2]<=-.016)]=hx('#fff4e0');G=[(V,F,C),(*tub([a+[0,-.036,.034],a+[0,-.050,.031]],[.0050,.0006],6),'#3a2c28')]
    for s in(1,-1): G.append((*bola(a+[s*.0165,-.028,.041],.0044,6,8),'#140c10'));G.append(pluma(a+[s*.029,-.004,.010],nor(V3(s*.12,1,-.25)),V3(s,0,.1),.056,.014,'#5a4028','#a88458',None,.01,6))
    pon('Petirrojo',*une(G),'pelo',B,imp=1.4)
PARTES=[alas,petalos,petirrojo]
