#!/usr/bin/env python3
"""Le poteau indicateur de la rencontre du Docteur (src/Doctor.cs) : cinq fleches de bois clouees a un pieu, qui montrent cinq directions et disent toutes "HERE". En volume, comme tools/planches.py.
  python3 tools/poteau.py color.pal [apercu.png]      -> art/depot/poteau.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box
from dinosaure import palette,egg
from planches import ink,lit
#  hauteur du milieu, angle autour du pieu, sens de la pointe, longueur, demi-hauteur, bois, encre
FL=[(80,-4,1,42,5.7,(168,136,92),(120,24,18)),(65.5,22,-1,46,5.9,(140,120,96),(30,26,22)),(51,2,1,40,5.5,(120,128,124),(206,208,196)),(36.5,14,-1,39,5.6,(158,120,78),(28,48,96)),(22.5,-2,1,35,5.2,(132,108,76),(110,20,16))]
def rend(seed=7):
    T=ink(['HERE'],34); r=np.random.RandomState(seed); tl=r.uniform(-.07,.07,len(FL)); C=[(np.cos(np.radians(a)),np.sin(np.radians(a))) for _,a,*_ in FL]
    def loc(p,k): z0,a,s,l,h,_,_=FL[k]; c,n=C[k]; x,y,z=p.T; u=x*c+y*n; v=-x*n+y*c; return u*s-l*.32,v-2.9,z-z0-tl[k]*u,s
    def fleche(p,k):
        u,v,w,s=loc(p,k); l,h=FL[k][3],FL[k][4]; ed=.45*np.sin(w*2.3+k)+.4*np.sin(u*1.1+k*2)
        corps=np.maximum(np.maximum(-u-l*.62-ed*.6,u-l*.36),np.abs(w)-h-ed*.35); pointe=np.maximum(np.maximum(l*.34-u,(u-l*.36)+np.abs(w)*1.05-h*1.5),np.abs(w)-h*1.42)
        return np.maximum(np.minimum(corps,pointe),np.abs(v)-.95)*.8
    def scene(p):
        x,y,z=p.T; q=np.stack([x-.035*z+.3*np.sin(z*.13),y+.25*np.sin(z*.17),z],1); pieu=np.maximum(box(q,(0,0,44),(2.2,2.0,47),.5),(z-90)+.5*q[:,0]); o=[(9,pieu)]+[(k,fleche(p,k)) for k in range(len(FL))]
        cl=[]
        for k in range(len(FL)):
            z0,a,s,l,h,_,_=FL[k]; c,n=C[k]
            for dz in (-2.3,2.3): cl.append(egg(p,(-n*4.1,c*4.1,z0+dz),(.6,.5,.6)))
        return o+[(8,np.min(cl,0))]
    def bois(k):
        def f(p,g,b):
            u,v,w,s=loc(p,k); l,h,base,en=FL[k][3],FL[k][4],np.array(FL[k][5],float),np.array(FL[k][6],float); gr=noise(u*.14+k*9,v*1.6,w*1.7,1.,60+k); c=base*(.46+.82*gr)[:,None]; gris=np.clip((b.big-.38)*2.3,0,1)*.5; c=c*(1-gris[:,None])+np.array([118,110,98])*(.5+.7*gr)[:,None]*gris[:,None]
            uw=l*.80; vh=h*1.6; t=lit(T,((u*s)+uw*.5+ (l*.11)*s)/uw,(vh*.5-w)/vh)*(v>.55); us=b.n1*.45+b.n3*.35+b.n2*.2; q=np.clip((t-.3)*3,0,1)*np.clip((.72-us)*9,.15,1); c=c*(1-q[:,None])+en*(.7+.5*b.n1)[:,None]*q[:,None]
            c[(np.abs(w-h*.3*np.sin(k*3.))<.3)&(np.abs(u)>l*.2)&(b.n2>.45)]*=.4; c[b.run>.67]*=.7; return c,.03
        return f
    def pieu(p,g,b): x,y,z=p.T; gr=noise(x*1.8,y*1.8,z*.13,1.,5); c=np.array([98,80,58])*(.42+.85*gr)[:,None]; c[z<5+4*b.n2]*=.6; return c,.02
    def clou(p,g,b): return RUST*(.5+.5*b.n1)[:,None],.3
    def pied(f,gx,gy): d=np.hypot(f[:,0],f[:,1]); n=noise(f[:,0],f[:,1],f[:,0]*0,1.6,3); return (d<6+3*n)&(n>.33),np.array([104,84,62])*(.55+.7*noise(gx.ravel(),gy.ravel(),gx.ravel()*0,.8,5))[:,None]
    return render(scene,{**{k:bois(k) for k in range(len(FL))},9:pieu,8:clou},140,140,66,112,seed=seed,foot=pied,shadow=60,dust=.35,bump=.26)
if __name__=='__main__':
    pal=palette(sys.argv[1]); p=write('poteau',rend(),pal)
    if len(sys.argv)>2: sheet([p],pal,sys.argv[2],z=6,W=900)
