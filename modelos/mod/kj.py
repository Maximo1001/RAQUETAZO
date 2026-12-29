"""piezas de regalia para los jefes (y arriba, +z al frente)"""
import sys;sys.path.insert(0,'/home/claude/mod')
from kit import *
I=np.eye(3)
def eje(d,ref=(0,0,1)): d=nor(np.asarray(d,float));x=np.cross(ref,d);x=nor(x) if np.linalg.norm(x)>1e-3 else V3(1,0,0);return np.stack([x,np.cross(d,x),d],1)   # columnas: x,y,eje
def tor(c,prof,d=(0,1,0),m=28,cols=None,col='#ffffff'): return torno(np.asarray(c,float),prof,eje(d),m,col,cols)
def anillo(c,d,r,g,col,m=40,n=8): return (*aro(np.asarray(c,float),eje(d),r,g,m,n),col)
def tubo_(P,r,col,n=None,m=10): P=np.asarray(P,float);P=spl(P,n) if n else P;return (*tub(P,r,m),col)
def cadena_(P,k,g,col):
    """eslabones a lo largo de P"""
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=max(2,int(L[-1]/(k*1.35)));G=[]
    for i in range(n):
        s=L[-1]*(i+.5)/n;p=np.array([np.interp(s,L,P[:,j]) for j in range(3)]);q=np.array([np.interp(min(L[-1],s+k*.5),L,P[:,j]) for j in range(3)])-np.array([np.interp(max(0,s-k*.5),L,P[:,j]) for j in range(3)]);R=eje(q);a,b=(R[:,0],R[:,1]) if i%2 else (R[:,1],R[:,0]);t=np.linspace(0,2*pi,13);G.append((*tub([p+R[:,2]*cos(x)*k*.95+a*sin(x)*k*.58 for x in t],g,6,cap=False),col))
    return G
def fuegoJ(c,h,r,s=0,cs=('#ff5a1c','#ff9a2a','#ffe06a')):
    """llama hacia +y"""
    M=np.array([[1,0,0],[0,0,1],[0,-1,0]],float);return [((V@M.T)+np.asarray(c,float),F,C) for V,F,C in llama((0,0,0),h,r,cs,s)]
