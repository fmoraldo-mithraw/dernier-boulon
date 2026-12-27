#!/usr/bin/env python3
# Apercu du Destinataire (la classe Addressee de src/Depths.cs fait le vrai) : tools/destinataire.py sortie.png dessin.frm... (color.pal et dessins dans work/get)
import struct,sys
from PIL import Image
pal=open('work/get/color.pal','rb').read()[:768]; C=[tuple(min(255,c*4) for c in pal[i*3:i*3+3]) for i in range(256)]
K=1.6; cache={}
def near(t):
    k=tuple(int(v)>>2 for v in t)
    if k not in cache: cache[k]=min(range(1,229),key=lambda i:sum(w*(a-b)**2 for w,a,b in zip((3,5,2),C[i],t)))
    return cache[k]
def pale(t):
    """une peau qui n'a jamais vu le jour : presque plus de couleur, sauf le rouge des plaies"""
    r,g,b=t; l=(r*3+g*5+b*2)/10
    if l<16: return t
    red=max(0,min(1,(r-g-55)/70)); v=min(255,l*1.28+22); P=(v,v*.955,v*.87); return tuple(p*(1-red*.75)+c*red*.75 for p,c in zip(P,t))
def turn(b,w,h):
    W,H=round(w*K),round(h*K); o=bytearray(W*H)
    for y in range(H):
        for x in range(W):
            sx=(x+.5)/K-.5; sy=(y+.5)/K-.5; x0=int(sx//1); y0=int(sy//1); fx=sx-x0; fy=sy-y0; tot=0; acc=[0,0,0]
            for X,Y,q in ((x0,y0,(1-fx)*(1-fy)),(x0+1,y0,fx*(1-fy)),(x0,y0+1,(1-fx)*fy),(x0+1,y0+1,fx*fy)):
                c=b[Y*w+X] if 0<=X<w and 0<=Y<h else 0
                if c: tot+=q; acc=[a+q*v for a,v in zip(acc,pale(C[c]))]
            if tot>=.5: o[y*W+x]=near([a/tot for a in acc])
    return W,H,bytes(o)
if __name__=='__main__':
    im=Image.new('RGB',(1900,330*len(sys.argv[2:])),(74,56,38)); y=5
    for f in sys.argv[2:]:
        d=open(f,'rb').read(); off=struct.unpack('>6I',d[34:58]); x=5
        for k in (2,3,4,1):
            p=62+off[k]; w,h=struct.unpack('>HH',d[p:p+4]); W,H,b=turn(d[p+12:p+12+w*h],w,h); q=Image.new('RGB',(W,H)); q.putdata([C[c] if c else (74,56,38) for c in b]); q=q.resize((W*2,H*2),0); im.paste(q,(x,y)); x+=q.size[0]+10
        y+=330
    im.save(sys.argv[1])
