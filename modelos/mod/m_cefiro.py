from kit import *
# Principe del Monzon: el viento le lleva la ropa. Un velo celeste que flota en arco sobre su cabeza, campanillas y abanicos de nube.
TOPE=14000;CARISMA={'cab':1.09,'mano':1.06,'pie':1.04}
CE,C2,BL,OR,ON,MO='#8adcf4','#3a8fd0','#ffffff','#f4c44c','#a8701a','#a08cf0'
def velo(col):
    y,zc,L=medidas();o=CFG['O'];W0={'spine01':1}
    P=spl([(.330,y-.02,zc+L*.66),(.390,y+.07,zc+L*1.10),(.335,y+.16,o[2]+.20),(.150,y+.21,o[2]+.420),(-.080,y+.20,o[2]+.440),(-.290,y+.15,o[2]+.250),(-.380,y+.07,zc+L*1.14),(-.330,y-.02,zc+L*.62)],90);T=nor(np.gradient(P,axis=0));V=[];C=[];m=7;ce=V3(0,y+.05,o[2]+.02)
    for i in range(90):
        t=i/89;n_=nor(P[i]-ce);b=nor(np.cross(T[i],n_));a=.9*sin(t*pi*5);w=b*cos(a)+n_*sin(a);an=.052*(.55+.45*sin(pi*t)**.5)
        for j in range(m): u=j/(m-1)*2-1;V.append(P[i]+w*u*an+nor(np.cross(T[i],w))*.010*sin(u*3+t*20));C.append(mix(hx(BL),mix(hx(CE),hx(MO),np.array([t]))[0],np.array([abs(u)**1.4]))[0] if abs(u)<.86 else hx(OR))
    V=np.array(V);F=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(89) for j in range(m-1)];N=nrm(V,F);k=len(V);V=np.vstack([V,V-N*.005]);F=F+[tuple(x+k for x in q[::-1]) for q in F];pon('VeloArco',V,F,np.vstack([C,C]),'tela',W0,imp=1.6)
    for s,n in((1,'L'),(-1,'R')):
        q=P[0] if s>0 else P[-1];Q=spl([q,q+[s*.05,.06,-.13],q+[s*.02,.13,-.30],q+[s*.08,.20,-.50]],24);W=cadena('velo'+n,'spine01',Q[[0,6,12,18,23]],r=.03,g=2.2,k=4,d=.94);V,F,C=tira(Q,np.tile(nor(V3(s*1,-.6,0)),(24,1)),.100,CE,MO,.005);t=np.tile(np.repeat(np.linspace(0,1,24),7),2);C=mix(C,hx(BL),np.clip(.6-t,0,1));C[t>.94]=hx(OR);pon('CaboVelo.'+n,V,F,C,'tela',W,imp=1.3)
    G=[]   # campanillas colgando del arco
    for t in(.20,.34,.5,.66,.80): i=int(t*89);p=P[i]-nor(P[i]-ce)*.045-V3(0,0,.03);G.append(torno(p,[(0,.030),(.010,.026),(.015,.004),(.023,-.014),(.019,-.014),(.010,.0),(0,.004)],m=14,cols=[OR,OR,OR,ON,ON,OR,OR]));G.append((*bola(p-[0,0,.018],.006,6,8),ON));G.append((*tub([p+[0,0,.030],P[i]],.0024,5),OR))
    pon('Campanillas',*une(G),'metal',W0)
def nubes(col):
    # dos nubes pequenas que se le han enganchado a los tobillos y al hombro
    for n,s in(('L',1),('R',-1)):
        f=hue('foot.'+n,0);r=rs(3+(s>0));G=[]
        for i in range(8): a=2*pi*i/8;k=.030+.018*r.rand();c=f+V3(cos(a)*.066,sin(a)*.066+.01,.050+.02*r.rand());V,F=bola(c,(k,k,k*.85),9,14);N=nrm(V,F);G.append((V,F,mix(hx('#a8c8f0'),hx(BL),np.clip(N[:,2]*.7+.65,0,1))))
        pon('Nube.'+n,*une(G),'pelo',{'lowerleg02.'+n:.5,'foot.'+n:.5})
PARTES=[velo,nubes]
