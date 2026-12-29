from kit import *
# Aqui se Paga: tres cabritas cruzan el puente que lleva a cuestas, con su farol y una cana de pescar.
TOPE=12000;CARISMA={'cab':1.20,'baja':.026,'pecho':[1.26,1.20],'tripa':[1.24,1.24],'brazo':1.32,'mano':1.40,'pierna':1.10,'pie':1.36}
OR,NE,MA='#f0b83c','#2a2028','#7a4a28'
def cabras(col):
    import lib;V=np.vstack([p['V'] for p in lib.VIEJO if p['n'].lower().startswith(('puente','baranda','tablon'))] or [np.array([[0,.2,0]])])+[0,0,CFG['off']];top=V[:,2].max();ym=V[V[:,2]>top-.10][:,1].mean();x0,x1=V[:,0].min(),V[:,0].max();G=[];r=rs(1)
    for i,(t,k,cc) in enumerate(((.18,.8,'#fff8f0'),(.48,1.,'#d8a878'),(.80,1.22,'#8a8098'))):
        a=V3(x0+(x1-x0)*t,ym+.01,top+.030*k);R=rot(0,0,72);X=lambda x,y,z:a+R@V3(x,y,z)*k;v=Vol(a-.15*k,a+.17*k,.0046);v.mas(v.ell(X(0,.012,.048),np.array((.028,.048,.027))*k,R));v.mas(v.tubo([X(0,-.026,.056),X(0,-.048,.092)],[.019*k,.016*k]),.012);v.mas(v.tubo([X(0,-.042,.098),X(0,-.078,.086)],[.0185*k,.011*k]),.01);v.mas(v.tubo([X(0,.055,.058),X(0,.072,.078)],[.010*k,.005*k]),.01)
        for x in(-.015,.015):
            for y in(-.020,.042): v.mas(v.tubo([X(x,y,.036),X(x,y,-.022)],[.0095*k,.007*k]),.006)
        V_,F=v.malla();N=nrm(V_,F);C=mix(hx(cc)*.72,hx(cc),np.clip(N[:,2]*.6+.6,0,1));G.append((V_,F,C))
        for s in(1,-1): G+=[(*tub(spl([X(s*.009,-.038,.112),X(s*.014,-.022,.140),X(s*.018,.006,.146)],8),lambda q:.0066*k*(1-q)+.001,7),'#a88a5a'),(*tub([X(s*.016,-.036,.100),X(s*.042,-.032,.094)],[.007*k,.003*k],6),cc),(*bola(X(s*.0160,-.054,.100),.0044*k,6,8),NE)]
        G.append((*tub([X(0,-.070,.078),X(0,-.070,.054)],[.007*k,.001],6),'#fff8f0'));G.append((*aro(X(0,-.037,.076),base(X(0,-.048,.092)-X(0,-.026,.056)),.019*k,.0045*k,14,6),['#e03a4a','#2a8ae0',OR][i]));G.append((*bola(X(0,-.056,.066),.0072*k,7,9),OR))
    pon('Cabritas',*une(G),'pelo',ESP,imp=1.7)
def cana(col):
    b=bk(.17,.40,.12);P=spl([b,b+[.05,.0,.40],b+[.14,-.06,.80],b+[.28,-.18,.98]],34);e=P[-1];pon('CanaPescar',*une([(*tub(P,lambda t:.0125*(1-.78*t),8),'#c89858'),(*tub([b-[.004,0,.05],b+[.01,0,.12]],.0165,9),MA),(*tub([b+[.0,.02,.14],b+[.0,.055,.14]],[.022,.022],14),OR)]),'cuerno',ESP);W=cadena('cana','spine01',[e,e+[0,0,-.12],e+[0,0,-.24],e+[0,0,-.34]],r=.03,g=9,k=5,d=.94,c=0);f=e+[0,0,-.285];V,F=bola(f,(.017,.013,.036),12,16);C=mix(hx('#ff9a4a'),hx('#ffe0a0'),np.clip((f[2]-V[:,2])*18+.4,0,1));pon('PezCana',*une([(*tub([e,f+[0,0,.034]],.0022,4),'#f4f4ff'),(V,F,C)]+lamina([(0,0),(.024,-.030),(0,-.020),(-.024,-.030)],f+[0,0,-.030],FRONTAL,.0035,'#ff7a3a')+[(*bola(f+[.006*s,-.011,.018],.0040,6,8),NE) for s in(1,-1)]),'coraza',W,imp=1.4)
PARTES=[cabras,cana]
