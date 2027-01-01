# canon.py : ou le rendu place l'eclair d'un tir, par personnage et par direction (croix verte : actuel, rose : nouveau)
import struct,sys,os
import numpy as np
from PIL import Image,ImageDraw
D='E:/hd2d-essai/torches/'; pal=np.frombuffer(open(D+'color.pal','rb').read()[:768],np.uint8).reshape(256,3).astype(int)
HOT=np.zeros(256,bool)
for i in range(1,256):
    c=pal[i]; HOT[i]=238<=i<=247 or (c.max()>50 and c.sum()>100)
AHEAD=[(4,-3),(5,0),(4,3),(-4,3),(-5,0),(-4,-3)]
def load(f):
    b=open(f,'rb').read(); nf=struct.unpack('>H',b[8:10])[0]; off=struct.unpack('>6I',b[34:58]); sx=struct.unpack('>6h',b[10:22]); sy=struct.unpack('>6h',b[22:34]); R=[]
    for d in range(6):
        p=62+off[d]; L=[]; x=sx[d]; y=sy[d]
        for k in range(nf):
            w,h,sz,ox,oy=struct.unpack('>2HI2h',b[p:p+12]); px=np.frombuffer(b[p+12:p+12+sz],np.uint8).reshape(h,w); p+=12+sz
            x+=ox; y+=oy; L.append((px,x-w//2,y-h))       # position du coin par rapport au pied
        R.append(L)
    return R
def old(L,k,d):
    px=L[k][0]; H=HOT[px]; ys,xs=np.nonzero(H)
    if not len(xs): return None
    f=xs*AHEAD[d][0]+ys*AHEAD[d][1]; i=f.argmax(); n=len(xs)-min(HOT[q[0]].sum() for q in L)
    return None if n<8 else (xs[i],ys[i],n)
if __name__=='__main__':
    names=sys.argv[1:]; S=3; W=110; o=Image.new('RGB',(6*W*S//1,len(names)*W*S),(70,70,90)); dr=ImageDraw.Draw(o)
    for r,n in enumerate(names):
        f=D+'tir/art_critters_'+n+'.frm'
        if not os.path.exists(f): f=D+'art_critters_'+n+'.frm'
        import canon; R=canon.CUR=load(f)
        for d in range(6):
            L=R[d]; k=max(range(len(L)),key=lambda k:max(HOT[R[1][k][0]].sum(),HOT[R[4][k][0]].sum())); px=L[k][0]; h,w=px.shape
            a=np.minimum(pal[px]*4,255).astype(np.uint8); a[px==0]=(70,70,90); im=Image.fromarray(a).resize((w*S,h*S),0); X=d*W*S+4; Y=r*W*S+14; o.paste(im,(X,Y))
            p=old(L,k,d); dr.text((X,r*W*S+1),f'{n} d{d} image {k}',fill=(255,255,255))
            if p: cx,cy=X+p[0]*S+1,Y+p[1]*S+1; dr.line((cx-9,cy,cx+9,cy),fill=(0,255,0),width=2); dr.line((cx,cy-9,cx,cy+9),fill=(0,255,0),width=2)
            try:
                from canon_neuf import new
                p=new(L,k,d)
                if p: cx,cy=X+p[0]*S+1,Y+p[1]*S+1; dr.ellipse((cx-8,cy-8,cx+8,cy+8),outline=(255,0,255),width=2)
            except ImportError: pass
    o.save('E:/hd2d-essai/vues/canon.png'); print(o.size)
