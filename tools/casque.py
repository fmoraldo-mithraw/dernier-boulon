#!/usr/bin/env python3
"""L'icone de l'armure des Rangers, d'apres l'image choisie par Fabien (le casque de Fallout New Vegas). Cette image n'est pas a nous : elle reste dans ../rangers, hors de git, comme les dessins des mods ;
sans elle, le mod garde notre propre dessin (art/inven/boranger.frm, tools/objets.py).
  python3 tools/casque.py image.png color.pal sortie.frm [apercu.png]
"""
import sys,struct
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
im=Image.open(sys.argv[1]).convert('RGB'); a=np.asarray(im).astype(float); H,W,_=a.shape; raw=np.frombuffer(open(sys.argv[2],'rb').read()[:768],np.uint8).reshape(256,3).astype(int)*4; PAL=np.minimum(raw,255)
# le contour du casque et du masque, releve a la main sur l'image (182 x 178) : ni le col, ni le manteau, ni la plaque (demande de Fabien)
TOUR=[(97,17.5),(104,19),(111,22),(117,28),(121.5,35),(125,43),(127,52),(128.5,61),(129.5,70),(130.5,77),(129,84),(125.5,89),(125.5,91),(128.2,92.5),(128.5,100),(127,107),(123.5,113),(119,117.5),(112,117.5),(107,119),(99,121),(92,121),(83,119.5),(76,115.5),(70,110.5),(66,105),(64,98.5),(60,101),(54,97.5),(49.5,92),(47.5,86),(47.5,80),(43.8,77),(43.5,70),(46.5,64),(48,58),(51.5,54),(54.5,51.5),(57,44),(60,36),(64,29),(70,23),(78,19.5),(87,18)]
k=8; M=Image.new('L',(W*k,H*k)); ImageDraw.Draw(M).polygon([(x*k*W/182,y*k*H/178) for x,y in TOUR],fill=255); full=np.asarray(M.resize((W,H),Image.BOX)).astype(float)/255; ys,xs=np.where(full>.2); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
h=72; w=round((x1-x0)*h/(y1-y0)); A=full[y0:y1,x0:x1]
def small(c): return np.asarray(Image.fromarray(c.astype(np.float32),'F').resize((w,h),Image.BOX))
al=small(A); rgb=np.stack([small(a[y0:y1,x0:x1,k]*A) for k in range(3)],-1)/np.maximum(al,.01)[...,None]; pic=Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(.8,45,1)); pic=ImageEnhance.Brightness(pic).enhance(1.18); c=np.asarray(pic).astype(float)
use=np.array([i for i in range(1,229) if PAL[i].sum()>0]); d=((PAL[use][None,None]-c[:,:,None])**2*np.array([3,5,2.])).sum(-1); px=np.where(al>.5,use[d.argmin(-1)],0).astype(np.uint8)
open(sys.argv[3],'wb').write(struct.pack('>IHHH6h6h6II',4,10,0,1,*([0]*18),12+h*w)+struct.pack('>HHIhh',w,h,h*w,0,0)+px.tobytes()); print('casque',w,h)
if len(sys.argv)>4:
    C=PAL.astype(np.uint8).copy(); C[0]=(40,44,34); v=Image.fromarray(C[px]); S=Image.new('RGB',(w*6+W*2+40,max(h*6,H*2)),(20,20,20)); S.paste(v.resize((w*6,h*6),0),(0,0)); S.paste(im.resize((W*2,H*2)),(w*6+20,0)); S.paste(v,(w*6+20,H*2-h if H*2>h*6 else h*6-h)); S.save(sys.argv[4])
