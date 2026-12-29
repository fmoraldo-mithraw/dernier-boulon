#!/usr/bin/env python3
"""Le terrier sous l'enceinte de Depotville (quete du sherif), en volume : un bourrelet de terre fraiche, un trou noir, des mottes, une laisse.
  python3 tools/terrier.py color.pal [apercu.png]      -> art/depot/terrier.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box,tube,wire
from dinosaure import palette,cone,egg
EARTH,CLOD,LEASH,DARK=range(4); r=np.random.default_rng(12)
clods=[((float(a),float(b),.4),float(s)) for a,b,s in zip(r.uniform(4,19,16)*np.cos(r.uniform(-1.9,1.9,16)),r.uniform(-19,19,16),r.uniform(.7,1.9,16))]
Z=1.75
def turn(p): x,y,z=p.T; return np.stack([(y-x)*.7071,(x+y)*.7071,z],1)/Z   # l'ouverture vers celui qui regarde
def shape(p): return [(m,d*Z) for m,d in inner(turn(p))]
def inner(p):
    x,y,z=p.T; n=noise(x,y,z,2.0,5)-.5; rough=2.2*n+.9*(noise(x,y,z,.8,8)-.5)
    mound=egg(p,(2.5,0,-1.5),(15,15.5,8.2))-rough; bay=egg(p,(9.5,.5,3.6),(10.5,7.2,5.6)); heap=np.maximum(mound,-bay+.4*n)
    back=egg(p,(-6,1,0),(8.5,12.5,8.8))-rough*1.2; heap=np.minimum(heap,np.maximum(back,-egg(p,(6,.5,3.2),(11,6.6,5.2))))
    dark=np.maximum(egg(p,(3.2,.5,2.2),(4.2,6.0,4.4)),x-3.4)
    c=np.min([egg(p,c,(s*1.2,s,s*.8))-.25*n for c,s in clods],0)
    lash=wire(p,[(6,-6,2.2),(10,-7.5,1.3),(14,-5.5,.6),(17,-8,.4),(20,-6.5,.4)],.42)
    return [(EARTH,np.maximum(heap,-z)*.7),(DARK,np.maximum(dark,-z)),(CLOD,np.maximum(c,-z)*.8),(LEASH,lash)]
def earth(p,g,b): x,y,z=p.T; w=noise(x,y,z,1.3,3); return np.array([104,80,56])*(.50+.62*w)[:,None]*(.80+.05*np.clip(z,0,5))[:,None],0
def clod(p,g,b): return np.array([112,88,62])*(.55+.6*b.n1)[:,None],0
def leash(p,g,b): return np.array([120,44,32])*(.7+.5*b.n1)[:,None],0
def dark(p,g,b): return np.array([9,7,6])*np.ones(len(p))[:,None],0
def soil(f,gx,gy): u=(f[:,1]-f[:,0])*.7071/Z; v=(f[:,0]+f[:,1])*.7071/Z; d=np.hypot((u-4)/21,v/19); n=noise(f[:,0],f[:,1],f[:,0]*0,1.6,4); return (d+.45*n<1.12)&(n>.30),np.array([98,76,54])*(.5+.7*noise(f[:,0],f[:,1],f[:,0]*0,.6,9))[:,None]
if __name__=='__main__':
    pal=palette(sys.argv[1]); made=[write('terrier',render(shape,{EARTH:earth,CLOD:clod,LEASH:leash,DARK:dark},130,90,65,52,seed=33,foot=soil,shadow=60,dust=.12,bump=.35,n=3),pal)]
    if len(sys.argv)>2: sheet(made,pal,sys.argv[2],z=6)
