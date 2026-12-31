#!/usr/bin/env python3
"""L'entree de la grotte de la Source : ce qui change entre la falaise ('source') et la falaise creusee ('bouche'), en une piece posee par-dessus. Ainsi, une partie ou la Source est deja visitee la recoit aussi.
  python3 tools/panorama.py color.pal DOSSIER bouche ; python3 tools/bouche.py color.pal DOSSIER   -> art/depot/bouche.frm"""
import sys,os
import numpy as np
from PIL import Image,ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dinosaure import palette,frm,ROOT
DX,DY=-18,2; HX,HY=24*DX+16*DY,12*DY-6*DX   # sa case, comptee depuis le point (0,0) de la falaise (102,86)
pal=palette(sys.argv[1]); D=sys.argv[2]; a=np.asarray(Image.open(os.path.join(D,'grand_bouche.png'))).astype(int); s=np.asarray(Image.open(os.path.join(D,'grand_source.png')).crop((576,440,960,880))).astype(int); X,Y=np.meshgrid(np.arange(384)+576-1180,np.arange(440)+440-640)
m=(np.abs(a[...,:3]-s[...,:3]).sum(-1)>0)&(a[...,3]>0)&(s[...,3]>0)&(np.abs(X-(-395))<112)&(Y>-30)
m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)))>127; m&=(a[...,3]>0)
lab=np.zeros(m.shape,bool); graine=np.zeros(m.shape,bool); graine[(np.abs(X+400)<10)&(Y>30)&(Y<60)]=True; graine&=m
while True:   # seulement d'un seul tenant avec le trou
    g=graine.copy(); g[1:]|=graine[:-1]; g[:-1]|=graine[1:]; g[:,1:]|=graine[:,:-1]; g[:,:-1]|=graine[:,1:]; g&=m
    if (g==graine).all(): break
    graine=g
m=graine; ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; x1+=(x1-x0)%2
cle={}
for i in range(1,229): cle.setdefault(tuple(int(v) for v in pal[i]),i)
ix=np.zeros((y1-y0,x1-x0),np.uint8)
for y,x in zip(ys,xs): ix[y-y0,x-x0]=cle[tuple(a[y,x,:3])]
frm(os.path.join(ROOT,'art/depot/bouche.frm'),ix,HX-(x0-604),HY-(y0-200)); print('bouche',ix.shape,'pied',HX-(x0-604),HY-(y0-200))
