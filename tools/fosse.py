#!/usr/bin/env python3
"""La fosse de la Fosse aux Paris (src/Doctor.cs) : un trou rond creuse a la pelle, ses parois tenues par quelques planches, un rebord pietine, des cailloux au fond, ceux qu'on a lances. A plat sur la carte : on marche dessus, et la machine se tient au milieu du fond.
  python3 tools/fosse.py color.pal [apercu.png]      -> art/depot/fosse.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from dinosaure import palette,egg
SOL,PIERRE,BOIS=range(3); R=92.; P=34.
def rend(seed=5):
    r=np.random.RandomState(seed); K=[(a,q,s) for a,q,s in zip(r.uniform(0,6.28,46),np.sqrt(r.uniform(0,1,46))*78,r.uniform(1.6,4.6,46))]; PL=[(np.radians(a),h) for a,h in ((62,30),(74,34),(86,33),(98,36),(110,31),(122,35),(134,29),(20,32),(8,34),(158,33),(170,30))]
    def bord(p): a=np.arctan2(p[:,1],p[:,0]); return R+3.5*np.sin(a*3+1)+2.5*np.sin(a*7)+3*(noise(p[:,0],p[:,1],p[:,0]*0,7.,seed)-.5)
    def scene(p):
        x,y,z=p.T; q=np.hypot(x,y); b=bord(p); n=noise(x,y,z,5.,seed+9)-.5
        trou=np.minimum(np.maximum(q-b-(z+P)*.16,-(z+P)+1.6*n),9e9)            # l'interieur : sous le sol, dans le rayon
        haut=z-1.6*n-3.6*np.exp(-((q-b-7)/7)**2)
        sol=np.maximum(haut,-trou)*.8; o=[(SOL,sol)]
        o.append((PIERRE,np.min([egg(p,(np.cos(a)*d,np.sin(a)*d,-P+s*.4),(s*1.2,s,s*.8)) for a,d,s in K],0)))
        ds=[]
        for a,h in PL:
            c,s=np.cos(a),np.sin(a); u=x*c+y*s; v=-x*s+y*c; w=z+P-h/2; d=np.maximum(np.maximum(np.abs(u-R+1.5-.10*(z+P)+3.5*0)-1.1,np.abs(v)-5.2),np.abs(w)-h/2); ds.append(d*.8)
        o.append((BOIS,np.min(ds,0))); return o
    def sol(p,g,b):
        x,y,z=p.T; q=np.hypot(x,y); c=np.array([116,94,70])*(.55+.55*b.n1)[:,None]; fond=z<-P+4; c[fond]=np.array([92,72,54])*(.5+.6*b.n1[fond])[:,None]; mur=(z<-3)&~fond; c[mur]=np.array([104,76,52])*(.42+.75*noise(x*.4,y*.4,z*1.6,1.,33)[mur])[:,None]; c[(b.n3>.68)]*=.72; k=(b.big>.66)&fond; c[k]*=np.array([.84,.70,.64]); return c,.02
    def pierre(p,g,b): return np.array([88,80,70])*(.42+.7*b.n1)[:,None],.05
    def bois(p,g,b): x,y,z=p.T; gr=noise(x*1.5,y*1.5,z*.13,1.,4); c=np.array([110,88,62])*(.4+.8*gr)[:,None]; c[b.run>.62]*=.6; return c,.02
    W,H=276,190; ax,ay=138,84
    rgb,on,_,_=render(scene,{SOL:sol,PIERRE:pierre,BOIS:bois},W,H,ax,ay,seed=seed,n=2,shadow=0,dust=.10,bump=.24,depth=(150,330))
    right,far,up,look=axes(); X,Y=np.meshgrid(np.arange(W)+.5-ax,np.arange(H)+.5-ay); s=np.sin(EL); f=X.ravel()[:,None]*right-(Y.ravel()/s)[:,None]*far; q=np.hypot(f[:,0],f[:,1]).reshape(H,W); n=noise(f[:,0],f[:,1],f[:,0]*0,5.,8).reshape(H,W)
    on=on&((q<R+9+16*n)); fin=(q>R+4+10*n)&(noise(f[:,0],f[:,1],f[:,0]*0,1.2,2).reshape(H,W)>.52); on=on&~fin
    return rgb,on,ax,ay+int(round(P*np.cos(EL)))            # le pied du dessin : le milieu du fond
if __name__=='__main__':
    pal=palette(sys.argv[1]); p=write('fosse',rend(),pal)
    if len(sys.argv)>2: sheet([p],pal,sys.argv[2],z=3,W=1000)
