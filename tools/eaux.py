#!/usr/bin/env python3
"""Les eaux posees au sol : la source des Khans, le filet d'eau claire, les flaques du collecteur. Une nappe au bord irregulier, sa profondeur, des rides qui accrochent la lumiere, de la boue et des cailloux autour.
Les premieres avaient l'air d'autocollants (des lignes claires dessinees sur un aplat).
  python3 tools/eaux.py color.pal [apercu.png]      -> art/depot/source.frm, filet.frm, flaque1.frm, flaque2.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from dinosaure import palette,egg
WATER,MUD,ROCK=range(3)
def pool(wx,wy,seed,deep,shallow,mud,rocks,rim=5.,moss=None,ripple=1.):
    """wx, wy : demi-axes le long de x et de y"""
    r=np.random.RandomState(seed); P=[]
    for k in range(rocks): a=r.uniform(0,2*np.pi); q=r.uniform(.98,1.16); s=r.uniform(1.2,3.6)*(1 if r.rand()<.8 else 1.5); P.append(((np.cos(a)*wx*q,np.sin(a)*wy*q,s*.15),(s*r.uniform(.9,1.4),s*r.uniform(.8,1.2),s*.62)))
    def edge(x,y):
        a=np.arctan2(y/wy,x/wx); e=np.hypot(x/wx,y/wy); w=1+.05*np.sin(a*2+seed)+.045*np.sin(a*3+seed*1.7)+.05*np.sin(a*5+seed*2.)+.035*np.sin(a*9+1)+.22*(noise(x,y,x*0,min(wx,wy)*.30,seed+30)-.5); return (e/w-1)*min(wx,wy)*.86+(noise(x,y,x*0,3.2,seed)-.5)*5+(noise(x,y,x*0,1.2,seed+1)-.5)*2.2   # negatif : dans l'eau
    def scene(p):
        x,y,z=p.T; e=edge(x,y); o=[(WATER,np.maximum(np.abs(z)-.12,e*.7)),(MUD,np.maximum(np.abs(z-.05-.35*np.clip(e/rim,0,1))-.14,np.maximum(-e,e-rim*(.55+.9*noise(x,y,x*0,2.1,seed+3)))*.7))]
        if P: o.append((ROCK,np.min([egg(p,c,s) for c,s in P],0)))
        return o
    def water(p,g,b):
        x,y,z=p.T; e=-edge(x,y); d=np.clip(e/(min(wx,wy)*.7),0,1)**.7; c=np.array(shallow,float)*(1-d[:,None])+np.array(deep,float)*d[:,None]; bed=noise(x,y,x*0,2.6,seed+7); c=c*(1+(bed[:,None]-.5)*(.55*(1-d[:,None])+.12))
        sky=noise(x*.5+y*.2,y*.5,x*0,6.5,seed+8); c=c+np.array([46,50,48])*np.clip((sky-.50)*2.2,0,1)[:,None]*.55
        n=noise(x*.55,y*1.25,x*0,2.3,seed+9)+.5*noise(x*.9,y*2.1,x*0,1.6,seed+10); cr=np.abs(n-.78)<.030*ripple; c[cr&(sky>.36)]+=np.array([40,44,42])*(.5+.9*b.n3[cr&(sky>.36)])[:,None]; dark=np.abs(n-.90)<.035*ripple; c[dark]*=.82; sh=e<1.3; c[sh]=c[sh]*.62
        if moss is not None: m=(noise(x,y,x*0,4.,seed+12)>.60)&(e<6+3*b.n2); c[m]=np.array(moss,float)*(.6+.7*b.n1[m])[:,None]
        return c,.0
    def muddy(p,g,b): x,y,z=p.T; e=edge(x,y); c=np.array(mud,float)*(.55+.75*b.n1)[:,None]*(.62+.4*np.clip(e/rim,0,1))[:,None]; return c,.10*(e<2)
    def rock(p,g,b): c=np.array([104,98,88])*(.5+.7*b.n1)[:,None]; c[b.n2>.6]*=.7; w=p[:,2]<.8; c[w]*=.55; return c,.08
    W=int(2.5*max(wx,wy)+34); H=int(W*.52); R=render(scene,{WATER:water,MUD:muddy,ROCK:rock},W,H,W//2,H//2,seed=seed,n=3,shadow=0,dust=0,bump=.05,amb=.42,sun=.72)
    rgb,on,ax,ay=R; h,w=on.shape; yy,xx=np.mgrid[0:h,0:w]; far=np.zeros_like(on)   # le bord se defait dans le sol
    lum=np.pad(on,1); edge_=on&~(lum[:-2,1:-1]&lum[2:,1:-1]&lum[1:-1,:-2]&lum[1:-1,2:]); on=on&~(edge_&(noise(xx*1.,yy*1.,xx*0,.8,seed+20)>.52)); return rgb,on,ax,ay
if __name__=='__main__':
    pal=palette(sys.argv[1]); made=[write('source',pool(116,116,3,(30,52,64),(86,104,96),(112,94,70),34,9,(66,84,46)),pal),write('filet',pool(86,86,8,(44,70,74),(112,122,112),(120,112,96),20,7),pal),
     write('flaque1',pool(106,106,14,(16,20,20),(44,48,44),(40,38,34),5,4,None,.8),pal),write('flaque2',pool(72,72,21,(16,20,20),(44,48,44),(40,38,34),3,3.4,None,.8),pal)]
    if len(sys.argv)>2: sheet(made,pal,sys.argv[2],z=4,bg=(104,86,66))
