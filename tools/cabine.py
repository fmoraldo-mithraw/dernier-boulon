#!/usr/bin/env python3
"""La cabine de police bleue de Church-City, en volume et usee : le bois a pris la pluie et le sable, la peinture se fend, les vitres sont encore allumees.
  python3 tools/cabine.py color.pal [apercu.png]           -> art/depot/cabine.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box,tube
from dinosaure import palette,egg,cone
WOOD,SIGN,PANE,NOTE,LAMP,METAL,CAP=range(7)
R=18.5; F=R+.2   # demi-largeur, et le plan des portes
TOP=ink(['POLICE  BOX'],40); LET=ink(['POLICE TELEPHONE','FREE','FOR USE OF','PUBLIC','ADVICE & ASSISTANCE','OBTAINABLE','PULL TO OPEN'],16)
def face(p,k):
    """Les deux faces visibles, ramenees a la meme : u de gauche a droite, d la profondeur devant le mur."""
    x,y,z=p.T; return (x,y) if k==0 else (y,-x)
def scene(p):
    x,y,z=p.T; m=np.minimum(box(p,(0,0,2.2),(R+3.4,R+3.4,2.2),.5),box(p,(0,0,42),(R-.6,R-.6,38),.3)); posts=np.min([box(p,(a*(R-1.6),b*(R-1.6),43),(2.8,2.8,39.4),.5) for a in (-1,1) for b in (-1,1)],0)
    roof=np.min([box(p,(0,0,86.2),(R+1.4,R+1.4,1.3),.4),box(p,(0,0,89.),(R-1.2,R-1.2,2.0),.4),box(p,(0,0,92.4),(R-4.4,R-4.4,2.0),.5)],0); pan=[]; panes=[]; sign=[]
    for k in (0,1):
        u,d=face(p,k); q=np.stack([u,d,z],1); wall=R-.6
        rails=np.min([box(q,(0,wall+.9,8.4),(R-2,1.2,3.2),.3),box(q,(0,wall+.9,75),(R-2,1.2,2.0),.3),box(q,(0,wall+1.1,42),(1.3,1.5,35),.3)]+[box(q,(s*8.2,wall+.8,zz),(7.2,1.1,1.25),.25) for s in (-1,1) for zz in (25.2,41.6,57.6)]+[box(q,(s*(R-3.4),wall+.8,42),(1.5,1.1,34),.25) for s in (-1,1)],0); m=np.minimum(m,rails)
        for s in (-1,1):   # les vitres : six carreaux par battant
            panes.append(box(q,(s*8.2,wall+.35,65.8),(6.2,.35,6.6),.1)); m=np.min([m,box(q,(s*8.2,wall+.75,65.8),(6.2,.5,.42),.1)]+[box(q,(s*8.2+a*2.1,wall+.75,65.8),(.42,.5,6.6),.1) for a in (-1,1)],0)
        sign.append(box(q,(0,R+1.6,80.6),(R-2.2,1.9,3.5),.3)); m=np.minimum(m,np.maximum(box(q,(0,R+1.5,80.6),(R-.8,2.3,4.6),.4),-box(q,(0,R+4.4,80.6),(R-2.6,1.6,3.3),.1)))
    note=box(p,(-8.2,F+.4,49.6),(5.4,.5,6.4),.1); metal=np.min([tube(p,(3.0,F+2.0,46),2,.55,3.4,.2),box(p,(-2.9,F+1.6,40.4),(.8,.5,1.7),.2)],0); lamp=np.min([tube(p,(0,0,98.6),2,2.3,2.6,.5)],0); cap=np.min([tube(p,(0,0,95.4),2,3.4,.9,.3),tube(p,(0,0,102),2,3.0,.6,.3),egg(p,(0,0,103),(2.4,2.4,1.5))]+[tube(p,(2.7*np.cos(a),2.7*np.sin(a),98.6),2,.35,3.,.1) for a in np.arange(4)*np.pi/2+.6],0)
    return [(WOOD,np.minimum(np.minimum(m,posts),roof)),(SIGN,np.min(sign,0)),(PANE,np.min(panes,0)),(NOTE,note),(METAL,metal),(LAMP,lamp),(CAP,cap)]
def wood(p,g,b):
    x,y,z=p.T; top=np.abs(g[:,2])>.7; grain=noise(x*1.7,y*1.7,z*.13,1.,31); c=np.array([34,62,112])*(.60+.55*grain)[:,None]; c=c*(.80+.4*b.big)[:,None]; fade=np.clip((b.n2-.45)*2,0,1)*.5; c=c*(1-fade[:,None])+np.array([74,96,122])*fade[:,None]   # le soleil l'a palie par plaques
    crack=(np.abs((x+y)*.9+3*b.n1-np.round((x+y)*.9+3*b.n1))<.07)&(b.n2>.5); c[crack]*=.45; lost=b.n1*.42+b.n3*.30+.28*b.n2+.12*np.clip(1-z/16,0,1)+.05*top; bare=lost>.625; c[bare]=np.array([92,80,64])*(.45+.8*grain[bare])[:,None]; edge=(lost>.585)&~bare; c[edge]=c[edge]*.6+np.array([96,104,110])*.3
    wet=np.clip(1-z/(9+7*b.n2),0,1); c=c*(1-.5*wet[:,None])+np.array([66,54,38])*.5*wet[:,None]; c[b.run>.66]*=.66; return c,np.where(bare,0,.16)
def sign(p,g,b):
    k=np.abs(g[:,1])>np.abs(g[:,0]); u=np.where(k,p[:,0],p[:,1]); v=p[:,2]; t=lit(TOP,(u+R-3)/(2*R-6),(83.4-v)/5.6); c=np.array([24,24,28])*(.7+.6*b.n1)[:,None]; w=t>.4; c[w]=np.array([226,220,196])*(.80+.3*b.n2[w])[:,None]; c[(b.n1*.5+b.n3*.5>.63)]=np.array([70,58,44]); return c,.2
def pane(p,g,b): return np.array([198,182,122])*(.62+.5*b.n2)[:,None],.5
def note(p,g,b):
    x,y,z=p.T; t=lit(LET,(x+13)/9.8,(55.4-z)/11.6); c=np.array([188,182,160])*(.7+.35*b.n2)[:,None]; c=c*(1-t[:,None]*.72); c[b.n1*.5+b.n2*.5>.62]=np.array([104,88,66]); return c,.1
def metal(p,g,b): c=np.array([150,146,136])*(.5+.6*b.n1)[:,None]; k=b.n2>.55; c[k]=RUST*(.6+.6*b.n3[k])[:,None]; return c,.6
def lamp(p,g,b): return np.array([190,196,190])*(.7+.4*b.n1)[:,None],.8
def cap(p,g,b): c=np.array([60,72,92])*(.6+.6*b.n1)[:,None]; k=b.n2>.5; c[k]=RUST*(.5+.7*b.n3[k])[:,None]; return c,.3
def glow(p,kind,b):
    k=np.where(kind==PANE,.62+.25*b.n2,np.where(kind==LAMP,.55,np.where(kind==SIGN,.0,0))); c=np.where((kind==LAMP)[:,None],np.array([206,214,196.]),np.array([214,176,92.])*(.72+.4*b.n1)[:,None]); return k,c
def foot(f,gx,gy):
    r=np.maximum(np.abs(f[:,0]),np.abs(f[:,1])); n=noise(f[:,0],f[:,1],f[:,0]*0,1.7,3); k=(r<R+8+4*n)&(n>.46); return k,np.array([108,90,68])*(.55+.7*noise(gx.ravel(),gy.ravel(),gx.ravel()*0,.8,5))[:,None]
if __name__=='__main__':
    pal=palette(sys.argv[1]); R_=render(scene,{WOOD:wood,SIGN:sign,PANE:pane,NOTE:note,METAL:metal,LAMP:lamp,CAP:cap},120,140,48,122,seed=61,glow=glow,foot=foot,shadow=62,dust=.4); px=write('cabine',R_,pal)
    if len(sys.argv)>2: sheet([px],pal,sys.argv[2])
