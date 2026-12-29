# Falda de tablas con cuadros grandes: la malla sigue los cuadros para que el color no se rompa
npl,RAY=16,5;xw,yw,cw=an_c(zw,.010);xh,yh,chh=an_c(z_cad+.02,.020);T1=[0,.10,.34,.46,.70,.82,.93,1];Q1=[0,.36,.46,.80];Vf=[];Ff=[];Cf=[]
AZO,MOR=hx('#33265c'),hx('#6a4fb0')
def pf(a,q,t):
    k=suave(t*1.5);x_=xw+(xh-xw)*k+.004+.062*t**1.2;y_=yw+(yh-yw)*k+.004+.062*t**1.2;c_=cw+(chh-cw)*k;tri=q/.80 if q<=.80 else (1-q)/.20;R_=(.005+.028*t)*(tri-.4);dx,dy=np.sin(a),-np.cos(a);return [dx*(x_+R_),c_+dy*(y_+R_),zw+(zh-zw)*t]
for p in range(npl):
    for k in range(4):
        q0,q1=Q1[k],Q1[k+1] if k<3 else 1.
        for i in range(len(T1)-1):
            t0,t1=T1[i],T1[i+1];A0,A1=(p+q0)/npl*2*PI_,(p+q1)/npl*2*PI_;b=len(Vf);Vf+=[pf(A0,q0,t0),pf(A1,q1 if k<3 else 1.,t0),pf(A1,q1 if k<3 else 1.,t1),pf(A0,q0,t1)];Ff.append((b,b+1,b+2,b+3))
            c=MOR if (p%2==0)!=(i in(2,3,4)) else AZO
            if i in(1,4) and 0: c=RO
            if k==1 or i in(3,): c=RO
            if i==6: c=BL
            if k==3: c=np.array(c)*.55
            Cf+=[c]*4
mete('falda',np.array(Vf),Ff,np.array(Cf),'falda',None);FAL=(xw,yw,cw,xh,yh,chh)
