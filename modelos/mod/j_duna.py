# Duna, la que fue diosa: alas de oro y lapislazuli abiertas tras los hombros, disco solar con serpientes y cartuchos que orbitan.
OR,O2,ON,LA,TU,RO,CR,NA='#ffcc4a','#fff2b0','#a8701c','#1c4ab8','#22c0b0','#e0402c','#fff0c8','#ff9a2a'
for s in(1,-1):
    G=[];c=V3(s*.30,1.52,-.50)
    for k,(m,l0,l1,w,dz,ca,cb,pt) in enumerate(((11,1.62,.80,.155,0,LA,TU,OR),(9,1.02,.52,.135,.045,TU,'#a8f4e0',LA),(7,.60,.34,.115,.085,RO,NA,OR))):
        for i in range(m):
            t=i/(m-1);a=radians(28+86*t);b=c+V3(s*.62*(1-t)**1.2,.40*(1-t)**.8,dz);d=nor(V3(s*sin(a),cos(a),-.06));l=l0+(l1-l0)*t;V,F,C=pluma(b,d,V3(0,0,1),l,w,ca,cb,pt,.05,14)[:3];q=((V-b)@d)/l;C=np.array(C);C[(np.abs(q-.55)<.018)|(np.abs(q-.74)<.018)]=hx(OR);G.append((V,F,C));G.append((*tub([b+d*.05+V3(0,0,.012),b+d*l*.92+V3(0,0,.008)],lambda z:.013*(1-.7*z),6),OR))
    P=spl([c+V3(-s*.05,-.06,.10),c+V3(s*.24,.22,.12),c+V3(s*.64,.44,.12),c+V3(s*.74,.40,.10)],20);G.append((*tub(P,lambda t:.088*(1-.35*t),11),OR));G+=[(*bola(P[i]+V3(0,0,.075),(.040,.040,.022),8,12),[TU,RO,LA][j%3]) for j,i in enumerate((4,9,14,18))];pon('e2',G,'metal',None,'alaD%d'%s,ao='ala%d'%s)
c=V3(0,.62,-.42);G=[(*tub([c+V3(sin(a)*.60,cos(a)*.60,0) for a in np.linspace(0,2*pi,65)],.045,9,cap=False),OR)]
for i in range(20): a=2*pi*i/20;d=V3(sin(a),cos(a),0);x=V3(cos(a),-sin(a),0);l=.30 if i%2 else .17;G+=lamina([(-.055,0),(.055,0),(.030,l*.6),(0,l),(-.030,l*.6)],c+d*.63,np.stack([x,d,np.cross(x,d)],1),.018,O2 if i%2 else NA,ON,.008)
pon('cab',G,'metal',None,'nimboD',ao='nim');pon('cab',[tor(c-V3(0,0,.02),[(0,.0),(.565,.0),(.565,.02),(0,.03)],(0,0,1),44,cols=[NA,'#ffb83a','#ffb83a','#ffe88a'])],'luz',0,'discoD')
for s in(1,-1):   # cobras de oro que coronan los hombros
    b=V3(s*1.12,1.86,.10);P=spl([b,b+V3(s*.06,.20,.12),b+V3(0,.42,.02),b+V3(-s*.02,.58,.12),b+V3(-s*.02,.62,.24)],30);V,F=tub(P,lambda t:.060-.012*t,11);C=np.where((np.sin(np.repeat(np.linspace(0,1,30),11)*60)>0)[:,None],hx(OR),hx(LA));C=np.vstack([C,np.tile(hx(OR),(max(0,len(V)-len(C)),1))])[:len(V)];G=[(V,F,C),(*bola(b+V3(-s*.01,.47,.045),(.155,.185,.045),13,19),OR),(*bola(b+V3(-s*.01,.46,.078),(.095,.125,.030),11,16),TU),(*bola(b+V3(-s*.02,.63,.25),(.066,.050,.090),11,15),OR)]+[(*bola(b+V3(-s*.02+e*.045,.655,.285),(.018,.018,.018),7,10),RO) for e in(1,-1)];pon('e2',G,'metal',None,'cobraD%d'%s)
