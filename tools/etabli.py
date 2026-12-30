#!/usr/bin/env python3
"""L'etabli de l'armurier, chez Rose Darkwater (Fabien : de quoi faire de l'electronique et des munitions traditionnelles), en volume. Long de cinq cases le long de x, contre un mur du fond.
  A gauche les munitions : la presse a recharger et son levier, des douilles debout, un creuset de plomb. A droite l'electronique : un oscilloscope allume, une bobine de fil, un fer a souder, deux cellules. Dessous, des caisses.
  python3 tools/etabli.py color.pal [apercu.png]      -> art/depot/etabli.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box,tube,wire
from dinosaure import palette,cone,egg
WOOD,IRON,BRASS,SCOPE,COIL,CRATE,LEAD,LAMP,CELL,RED=range(10)
L=62; D=13; H=27
def cyl(p,c,r,h): q=p-np.array(c,float); return np.maximum(np.hypot(q[:,0],q[:,1])-r,np.abs(q[:,2]-h/2)-h/2)
def scene(p):
    x,y,z=p.T; o=[]
    top=np.min([box(p,(0,(k-1)*8.6,H),(L,4.15,1.2),.25) for k in range(3)],0); legs=np.min([box(p,(sx*(L-5),sy*(D-3),H/2),(1.9,1.9,H/2),.3) for sx in (-1,0,1) for sy in (-1,1)],0); low=box(p,(0,0,7),(L-4,D-3,.9),.2); back=box(p,(0,-D+.6,H+4),(L,.8,3.6),.2)
    o.append((WOOD,np.min([top,legs,low,back],0)))
    # la presse : un pied, une colonne en C, le levier et sa boule
    X=-38; press=np.min([box(p,(X,2,H+2.2),(6,5,1.2),.4),box(p,(X-3.4,2,H+11),(1.7,2.6,9),.6),box(p,(X,2,H+20),(5.4,3.,1.9),.6),cyl(p,(X+2.4,2,H+3),1.5,6),cyl(p,(X+2.4,2,H+14),1.9,5),wire(p,[(X+1,5.5,H+7),(X+7,8,H+13),(X+9,9,H+21)],.85),cone(p,(X-1,2,H+21.5),(X-1,2,H+29),2.1,3.6)],0)
    vice=np.min([box(p,(-8,8.5,H+3.6),(4.4,2.2,2.4),.4),box(p,(-8,12.5,H+3.8),(3.9,1.2,2.2),.4),wire(p,[(-8,13,H+3),(-8,17.5,H+3)],.7),wire(p,[(-11,17.5,H+3),(-5,17.5,H+3)],.5)],0); iron=np.min([wire(p,[(41,8,H+1.8),(49,6,H+2.6)],.8),box(p,(50,-1,H+2),(2.6,2.6,.8),.3)],0)
    tools=np.min([wire(p,[(-24+k*4.4,-D+1.8,H+7.3),(-24+k*4.4,-D+1.8,H+1.8)],.75) for k in range(5)],0)
    o.append((IRON,np.min([press,vice,iron,tools],0))); o.append((RED,np.min([egg(p,(X+9.2,9.2,H+22.6),(1.9,1.9,1.9)),wire(p,[(50.5,5.7,H+2.7),(55,4.2,H+3.2)],1.15)],0)))
    # les douilles, debout en rangs, et un tas
    sh=[(-26+i*2.7,3+j*2.9,1.0,4.4+.5*((i*7+j*3)%3)) for i in range(5) for j in range(3)]; heap=[(-52+2.3*np.cos(a)*r,6+1.9*np.sin(a)*r,1.) for a,r in ((0,.2),(1,1.5),(2.2,1.7),(3.4,1.4),(4.5,1.8),(5.4,1.6))]
    o.append((BRASS,np.min([cyl(p,(a,b,H+1),r,h) for a,b,r,h in sh]+[wire(p,[(a,b,H+2.1),(a+2.6,b+1.3,H+2.3)],1.0) for a,b,_ in heap],0)))
    pot=np.maximum(cyl(p,(-53,-4,H+1),4.4,6),-cyl(p,(-53,-4,H+4),3.4,6)); o.append((LEAD,np.minimum(pot,cyl(p,(-53,-4,H+1),3.6,4.4))))
    o.append((SCOPE,np.min([box(p,(22,-4,H+8.4),(9.,6.4,7.2),.9),box(p,(22,-4,H+16.4),(3.2,1.2,.8),.4)],0)))
    coil=np.min([np.maximum(np.hypot(y-2.,z-H-5.6)-3.5,np.abs(x-37)-3.6),np.maximum(np.hypot(y-2.,z-H-5.6)-4.6,np.minimum(np.abs(x-33.2),np.abs(x-40.8))-.6)],0); o.append((COIL,np.minimum(coil,wire(p,[(35,5,H+3),(31,8,H+1.8),(26,10,H+1.8),(20,8,H+1.8)],.45))))
    o.append((CELL,np.min([box(p,(9,3,H+4.),(2.7,2.2,3.),.4),box(p,(14.2,6.5,H+2.6),(2.7,2.2,1.7),.4)],0)))
    # une lampe d'architecte, penchee sur l'etabli
    o.append((LAMP,np.min([cyl(p,(3,-8,H+1),3.2,1.6),wire(p,[(3,-8,H+2),(-1,-8,H+17),(7,-4,H+27)],.75),cone(p,(7,-4,H+27.5),(9.6,-1.5,H+22.4),1.5,4.2)],0)))
    cr=np.min([box(p,(-44,1,12.4),(9,6.4,4.6),.4),box(p,(-22,-1,12),(8,6.4,4.2),.4),box(p,(16,0,13),(10,7,5.2),.4),box(p,(41,2,11.6),(8,6,3.8),.4)],0); o.append((CRATE,cr)); return o
def wood(p,g,b): x,y,z=p.T; gr=noise(x*.16,y*1.7,z*1.7,1.,3); c=np.array([108,80,52])*(.46+.8*gr)[:,None]; burn=(b.big>.60)&(z>H); c[burn]*=.58; oil=(b.n2>.68)&(z>H); c[oil]=c[oil]*.6+np.array([28,26,24])*.4; return c,.05
def iron(p,g,b): c=np.array([78,82,84])*(.6+.55*b.n1)[:,None]; r=b.n2>.55; c[r]=c[r]*.35+RUST*(.6+.6*b.n1[r])[:,None]*.65; return c,.5
def brass(p,g,b): return np.array([196,150,66])*(.62+.5*b.n1)[:,None],.7
def lead(p,g,b): x,y,z=p.T; hot=(np.hypot(x+53,y+4)<3.5)&(z>H+4); c=np.array([62,58,54])*(.6+.5*b.n1)[:,None]; c[hot]=np.array([168,170,166])*(.8+.3*b.n1[hot])[:,None]; return c,.4
def scope(p,g,b):
    x,y,z=p.T; c=np.array([104,108,92])*(.60+.5*b.n1)[:,None]; r=b.run>.62; c[r]=c[r]*.5+RUST*.45; f=(y>2.0); u,v=x-19.5,z-H-9.2; s=f&(np.abs(u)<4.6)&(np.abs(v)<4.2); c[s]=np.array([10,34,18]); w=s&(np.abs(v-2.2*np.sin(u*1.35))<.75); c[w]=np.array([110,236,120]); k=f&(np.hypot(x-27.6,((z-H-3.2)%3.6)-1.8)<1.05); c[k]=np.array([34,32,30]); return c,.25
def coil(p,g,b): x,y,z=p.T; c=np.array([176,96,48])*(.55+.45*(np.sin(x*4.2)>0)+.15*b.n1)[:,None]; w=(np.abs(np.abs(x-37)-3.8)<.75)&(z>H+1.2); c[w]=np.array([96,84,66])*(.7+.4*b.n1[w])[:,None]; return c,.3
def crate(p,g,b):
    x,y,z=p.T; c=np.array([92,94,60])*(.50+.6*b.n1)[:,None]; k=x<-32; c[k]=np.array([112,86,56])*(.45+.7*noise(x[k]*.2,y[k]*1.4,z[k]*1.4,1.,9))[:,None]; s=(y>4)&(np.abs(z-13)<1.1)&(np.abs(((x+90)%5)-2.5)<1.6)&~k; c[s]=np.array([196,184,140])*(.6+.4*b.n1[s])[:,None]; r=b.n2>.66; c[r]=c[r]*.6+RUST*.35; return c,.05
def lamp(p,g,b): c=np.array([58,72,66])*(.6+.6*b.n1)[:,None]; r=b.n2>.62; c[r]=RUST*.8; return c,.4
def cell(p,g,b): x,y,z=p.T; c=np.array([86,92,98])*(.6+.5*b.n1)[:,None]; w=(np.abs(z-H-4)<.8)&(x<12); c[w]=np.array([208,172,58]); return c,.4
def red(p,g,b): return np.array([146,40,30])*(.6+.6*b.n1)[:,None],.3
def glow(p,k,b): x,y,z=p.T; d=np.linalg.norm((p-np.array([13,4,H]))*np.array([1,1,1.3]),axis=1); g=np.clip(1-d/17,0,1)*.20*(z<H+20); return g,np.array([236,206,140.])
if __name__=='__main__':
    pal=palette(sys.argv[1]); R=render(scene,{WOOD:wood,IRON:iron,BRASS:brass,SCOPE:scope,COIL:coil,CRATE:crate,LEAD:lead,LAMP:lamp,CELL:cell,RED:red},190,130,92,88,seed=33,n=4,shadow=90,dust=.10,bump=.12,glow=glow)
    px=write('etabli',R,pal)
    if len(sys.argv)>2: sheet([px],pal,sys.argv[2],z=6)
