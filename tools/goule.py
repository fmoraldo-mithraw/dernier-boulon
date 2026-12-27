#!/usr/bin/env python3
# Apercu de la goule femme (src/Ghoul.cs fait la vraie) : tools/goule.py sortie.png dessin.frm... (color.pal et dessins dans work/get)
import struct,sys
from PIL import Image
pal=open('work/get/color.pal','rb').read()[:768]; C=[tuple(min(255,c*4) for c in pal[i*3:i*3+3]) for i in range(256)]
FLESH=[195,194,193,192,191,190]; GREEN=[75,74,73,72,71,70]; HAIR=[204,78,77,203,76]
def kind(c):
    r,g,b=C[c]
    if c>=229 or r<36 or r-b<14: return 0
    if r-g<=max(12,r*0.24) and b<g*0.62: return 2       # blond
    return 1                                            # peau
def noise(x,y,s):
    def v(a,b): n=(a*374761393+b*668265263+s*69069)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&1023)/1023
    a,b=x//3,y//3; fx,fy=(x%3)/3,(y%3)/3
    return (v(a,b)*(1-fx)+v(a+1,b)*fx)*(1-fy)+(v(a,b+1)*(1-fx)+v(a+1,b+1)*fx)*fy
def turn(b,w,h):
    o=bytearray(b)
    for y in range(h):
        for x in range(w):
            c=b[y*w+x]
            if not c: continue
            k=kind(c)
            if not k: continue
            r,g,bb=C[c]; l=(r*3+g*5+bb)/9; X,Y=x-w//2+64,h-y; n=noise(X,Y,1)
            if k==2 and noise(X,Y,7)<0.42: o[y*w+x]=HAIR[min(4,int(l/34))]; continue
            ramp=GREEN if n>0.55 else FLESH
            o[y*w+x]=ramp[min(5,max(0,int((l-22)/22)))]
    return bytes(o)
if __name__=='__main__':
    im=Image.new('RGB',(1300,390*len(sys.argv[2:])),(90,80,70)); y=5
    for f in sys.argv[2:]:
        d=open(f,'rb').read(); off=struct.unpack('>6I',d[34:58]); x=5
        for k in (2,3,1,0):
            p=62+off[k]
            for _ in range(1):
                w,h=struct.unpack('>HH',d[p:p+4]); b=turn(d[p+12:p+12+w*h],w,h); q=Image.new('RGB',(w,h)); q.putdata([C[c] if c else (90,80,70) for c in b]); q=q.resize((w*6,h*6),0); im.paste(q,(x,y)); x+=w*6+10
        y+=390
    im.save(sys.argv[1])
