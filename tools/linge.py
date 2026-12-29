#!/usr/bin/env python3
"""Le linge des Rivets et le bouquet, en volume.
  python3 tools/linge.py color.pal [apercu.png]      -> art/signs/322.frm (linge), art/signs/359.frm (bouquet)
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box,tube,wire
from dinosaure import palette,cone,egg
CLOTH,POLE,ROPE,STEM,PETAL,HEART,RAG=range(7)
# le fil suit l'axe y (vers le bas a droite), comme l'ancien ; (centre, largeur, longueur, couleur, forme)
L=104; items=[(-39,17,27,(146,142,132),0),(-20,13,33,(74,92,132),1),(0,19,22,(158,148,122),0),(19,14,30,(128,66,46),2),(37,15,20,(140,130,108),0)]
def sag(y): return 58-7.5*(1-(y/(L/2))**2)+.4*np.sin(y*.3)
def linen(p):
    x,y,z=p.T; o=[]; ds=[]
    for k,(c,w,h,_,shape) in enumerate(items):
        top=sag(y); d=top-z; v=np.clip(d/h,0,1); fold=1.5*v*np.sin((y-c)*.85+k*1.7+.6*np.sin(z*.2))+.8*v*np.sin((y-c)*1.9+k)+2.4*v*v*np.sin(k*2.1+1.)+.7*np.sin(z*.35+k)*v; half=w/2*(1-.10*v+.05*np.sin(z*.5+k))
        if shape==1: half=np.where(v<.32,w/2*1.25,w/2*.74)   # une chemise pendue par le bas : les manches tombent
        q=np.maximum(np.maximum(np.abs(x-fold)-.62,np.abs(y-c)-half),np.maximum(d-h-.9*np.sin(y*.9+k)-.6*np.sin(y*2.3),-d-.6)); ds.append(q*.62)
        if shape==2: ds[-1]=np.maximum(ds[-1],-np.maximum(np.abs(y-c)-1.3-.10*(d-h*.35),h*.38-d)*.7)   # un pantalon : deux jambes
        if shape==1:
            for s in (-1,1): ds.append(cone(p,(fold.mean()*0,c+s*w*.56,sag(c)-6.),(1.2*s,c+s*w*.74,sag(c)-19.),2.2,1.7)*.8)
    pts=[(0,a,float(sag(a))+.2) for a in np.linspace(-L/2,L/2,11)]; pins=np.min([box(p,(0,c+s*(w/2-2.4),float(sag(c+s*(w/2-2.4)))-.2),(1.1,.5,1.7),.2) for c,w,_,_,_ in items for s in (-1,1)],0)
    poles=[]
    for s in (-1,1): q=np.stack([x-.02*z*s,y-s*(L/2+.02*z),z],1); poles.append(np.maximum(np.maximum(np.hypot(q[:,0],q[:,1])-(1.9+.25*np.sin(z*.4)),z-62),-z)); 
    return [(CLOTH,np.min(ds,0)),(ROPE,wire(p,pts,.42)),(POLE,np.min(poles+[pins],0))]
def cloth(p,g,b):
    x,y,z=p.T; i=np.argmin([np.abs(y-c)-w*.55 for c,w,_,_,_ in items],0); c=np.array([a[3] for a in items],float)[i]*(.80+.30*b.n1)[:,None]; st=(i==2)&(((y+80)%4.2)<1.1); c[st]=np.array([92,64,58])*(.8+.3*b.n1[st])[:,None]; plaid=(i==1)&((((y+80)%4.5)<.9)|((z%4.5)<.9)); c[plaid]*=.72; stain=np.clip((b.big-.5)*3,0,1)*.55; c=c*(1-stain[:,None])+np.array([96,78,54])*stain[:,None]; low=np.clip(1-(z-22)/14,0,1)*.35*b.n2; c=c*(1-low[:,None]); patch=(i==0)&(np.abs(y+42)<3)&(np.abs(z-36)<3.4); c[patch]=np.array([104,96,112])*(.7+.4*b.n1[patch])[:,None]; hole=(b.n1*.5+b.n2*.5>.70); c[hole]*=.45; return c,.0
def pole(p,g,b): x,y,z=p.T; gr=noise(x*1.8,y*1.8,z*.14,1.,3); return np.array([100,80,58])*(.42+.9*gr)[:,None],.02
def rope(p,g,b): return np.array([128,110,80])*(.6+.5*b.n1)[:,None],0
def soil(f,gx,gy): d=np.minimum(np.hypot(f[:,0],f[:,1]-L/2),np.hypot(f[:,0],f[:,1]+L/2)); n=noise(f[:,0],f[:,1],f[:,0]*0,1.5,4); k=(d<5+2*n)&(n>.36); return k,np.array([104,84,62])*(.55+.7*noise(gx.ravel(),gy.ravel(),gx.ravel()*0,.8,5))[:,None]
# le bouquet : couche par terre, les tiges nouees dans un chiffon
fl=[((9.5,-3.2,3.2),2.3,(150,42,34)),((11.4,.4,4.4),2.5,(184,148,52)),((9.6,3.4,3.0),2.2,(178,168,150)),((6.8,-1.2,4.6),2.1,(178,168,150)),((7.4,2.2,5.2),2.1,(150,42,34)),((12.8,-2.6,2.4),1.9,(184,148,52)),((5.6,4.6,2.4),1.7,(104,66,112))]
def bunch(p):
    o=[]; stems=np.min([wire(p,[(-10.5,(k-3)*.5,.9),(-3,(k-3)*.28,1.6),tuple(np.array(c)*[.9,.8,.8])],.42) for k,(c,_,_) in enumerate(fl)],0); leaf=np.min([egg(p,c,r) for c,r in (((1,-3.2,1.4),(3.4,1.0,.5)),((3,3.6,1.6),(3.2,1.1,.5)),((-1,2.6,1.2),(2.6,.9,.5)))],0); o.append((STEM,np.minimum(stems,leaf)))
    pet=[]; heart=[]
    for k,(c,r,_) in enumerate(fl):
        c=np.array(c); 
        for a in np.arange(6)*np.pi/3+k: pet.append(egg(p,c+r*.72*np.array([.45*np.cos(a)+.2,np.sin(a),.75*np.cos(a)]),(r*.42,r*.5,r*.5)))
        heart.append(egg(p,c+np.array([.7,.3,.5]),(r*.36,r*.36,r*.36)))
    o.append((PETAL,np.min(pet,0))); o.append((HEART,np.min(heart,0))); o.append((RAG,np.min([tube(p,(-3.6,0,1.7),0,2.3,1.5,.5),cone(p,(-3.6,1.8,2.2),(-6.2,5.4,.6),.8,.5),cone(p,(-3.4,1.8,2.),(-1.8,6.2,.5),.8,.45)],0))); return o
def stem(p,g,b): return np.array([74,86,48])*(.55+.6*b.n1)[:,None]*np.where(b.n2>.6,.75,1.)[:,None],.05
def petal(p,g,b): i=np.argmin([np.linalg.norm(p-np.array(c),axis=1) for c,_,_ in fl],0); c=np.array([f[2] for f in fl],float)[i]*(.68+.5*b.n1)[:,None]; k=b.n2>.62; c[k]=c[k]*.6+np.array([78,58,38])*.4; return c,.05
def heart(p,g,b): return np.array([70,48,26])*(.7+.5*b.n1)[:,None],0
def rag(p,g,b): return np.array([146,130,104])*(.55+.55*b.n1)[:,None],0
if __name__=='__main__':
    pal=palette(sys.argv[1]); made=[write('322',render(linen,{CLOTH:cloth,POLE:pole,ROPE:rope},150,150,56,92,seed=71,foot=soil,shadow=90,dust=.05,bump=.12,light=(-.62,.40,.68)),pal,'art/signs'),
     write('359',render(bunch,{STEM:stem,PETAL:petal,HEART:heart,RAG:rag},50,36,20,20,seed=5,shadow=30,dust=.0,n=6,amb=.34),pal,'art/signs')]
    if len(sys.argv)>2: sheet(made,pal,sys.argv[2],z=6)
