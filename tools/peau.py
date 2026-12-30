#!/usr/bin/env python3
"""La peau peinte d'Erdem (content/76 et 79) : tendue entre deux piquets, au milieu du camp khan. On y voit les mules, les futs, la fontaine, et le garcon avec son chien. En volume, comme tools/planches.py.
  python3 tools/peau.py color.pal [apercu.png]      -> art/depot/peau.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box
from dinosaure import palette,egg
PEAU,PIQUET,LIEN=range(3); L=33.; H0,H1=15.,55.
def seg(p,a,b,r): a,b=np.array(a,float),np.array(b,float); q=p-a; d=b-a; t=np.clip((q@d)/(d@d),0,1); return np.linalg.norm(q-t[:,None]*d,axis=1)-r
def rend(seed=9):
    zc=(H0+H1)/2; hh=(H1-H0)/2
    def forme(x,z):
        u,v=x/L,(z-zc)/hh; r=np.maximum(np.abs(u),np.abs(v)); creux=.13*np.cos(np.clip(u,-1,1)*np.pi/2)*(np.abs(v)>.5)+.10*np.cos(np.clip(v,-1,1)*np.pi/2)*(np.abs(u)>.5); return r+creux+.05*(noise(x,z,x*0,7.,seed)-.5)-1.
    def scene(p):
        x,y,z=p.T; f=forme(x,z); ond=1.6*np.sin(x*.11+.5)*np.cos((z-zc)*.09)+.5*np.sin(z*.4); o=[(PEAU,np.maximum(np.abs(y-ond)-.7,f*15)*.7)]
        o.append((PIQUET,np.minimum(box(np.stack([x+L+7-.05*z,y,z],1),(0,0,30),(1.8,1.7,33),.5),box(np.stack([x-L-7+.04*z,y,z],1),(0,0,31),(1.8,1.7,34),.5))))
        c=[((-L+3,0,H1-3),(-L-4.5,0,H1+2)),((-L+3,0,H0+3),(-L-6,0,H0-3)),((L-3,0,H1-3),(L+4.8,0,H1+3)),((L-3,0,H0+3),(L+6.4,0,H0-2)),((-L+4,0,zc),(-L-5.2,0,zc)),((L-4,0,zc),(L+5.6,0,zc))]
        o.append((LIEN,np.min([seg(p,a,b,.55) for a,b in c],0))); return o
    def peau(p,g,b):
        x,y,z=p.T; n2=noise(x,z,x*0,11,3); c=np.array([188,154,112])*(.52+.5*b.n1)[:,None]; k=n2>.63; c[k]=np.array([140,98,64])*(.5+.55*b.n1[k])[:,None]; m=forme(x,z); c[m>-.12]*=.72
        v=z-zc; us=b.n1*.5+b.n3*.3+b.n2*.2; ok=(us<.66)&(y>-.5)
        def trait(d,coul,e=1.): q=(d<e)&ok; c[q]=np.array(coul,float)*(.65+.55*b.n1[q])[:,None]
        for mx in (-24,-15):                                    # les mules, chargees
            trait(np.maximum(np.abs(x-mx)-3.6,np.abs(v-6)-1.7),(54,34,26)); [trait(np.maximum(np.abs(x-mx-d)-.7,np.abs(v-2.6)-2.6),(54,34,26)) for d in (-2.8,2.8)]; trait(np.hypot(x-mx-4.6,v-9)-1.5,(54,34,26)); trait(np.maximum(np.abs(x-mx)-1.7,np.abs(v-9.6)-1.8),(26,22,24))
        for fx in (-6,-1.5): trait(np.maximum(np.abs(x-fx)-1.6,np.abs(v-5)-2.6),(26,22,24))      # les futs
        trait(np.abs(np.hypot((x-19)*.8,v-3)-5.2)-.9,(110,40,28)); trait(np.maximum(np.abs(x-19)-.9,np.abs(v-7)-4.5),(52,74,96)); trait(np.abs(np.abs(x-19)-2.6-.12*(10-v))-.8+99*(np.abs(v-8.5)>3),(52,74,96))      # la fontaine
        trait(np.hypot(x-3,v+4.6)-2.5,(120,44,30)); trait(np.maximum(np.abs(x-3)-1.5,np.abs(v+10)-3.4),(120,44,30)); trait(np.minimum(seg(np.stack([x,v,x*0],1),(3,-8,0),(8.5,-5,0),.8),seg(np.stack([x,v,x*0],1),(3,-8,0),(-2.4,-5,0),.8)),(120,44,30),.6)      # le garcon, les bras leves
        trait(np.maximum(np.abs(x-14)-3,np.abs(v+11.4)-1.2),(58,40,30)); [trait(np.maximum(np.abs(x-14-d)-.6,np.abs(v+13.6)-1.6),(58,40,30)) for d in (-2.4,2.4)]; trait(np.hypot(x-10.4,v+9.3)-1.4,(58,40,30))      # le chien
        trait(np.abs(v+16.6+.6*np.sin(x*.4))-.6+99*(np.abs(x)>26),(96,60,40)); c[b.run>.66]*=.82; return c,.03
    def piquet(p,g,b): x,y,z=p.T; gr=noise(x*1.8,y*1.8,z*.13,1.,5); c=np.array([104,84,60])*(.42+.85*gr)[:,None]; c[z<5+4*b.n2]*=.6; return c,.02
    def lien(p,g,b): return np.array([92,70,48])*(.5+.6*b.n1)[:,None],.02
    def pied(f,gx,gy): d=np.minimum(np.hypot(f[:,0]-L-7,f[:,1]),np.hypot(f[:,0]+L+7,f[:,1])); n=noise(f[:,0],f[:,1],f[:,0]*0,1.6,3); return (d<4.5+3*n)&(n>.33),np.array([104,84,62])*(.55+.7*noise(gx.ravel(),gy.ravel(),gx.ravel()*0,.8,5))[:,None]
    return render(scene,{PEAU:peau,PIQUET:piquet,LIEN:lien},130,120,60,84,seed=seed,n=3,foot=pied,shadow=70,dust=.12,bump=.22)
if __name__=='__main__':
    pal=palette(sys.argv[1]); p=write('peau',rend(),pal)
    if len(sys.argv)>2: sheet([p],pal,sys.argv[2],z=6,W=900)
