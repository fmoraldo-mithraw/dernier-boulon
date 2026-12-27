#!/usr/bin/env python3
# Apercu du Destinataire (la classe Paper de src/Depths.cs fait le vrai) : tools/papier.py sortie.png dessin.frm... (color.pal et dessins dans work/get)
import struct,sys
from PIL import Image
pal=open('work/get/color.pal','rb').read()[:768]; C=[tuple(min(255,c*4) for c in pal[i*3:i*3+3]) for i in range(256)]
PAPER=sorted([i for i in range(1,229) if C[i][0]>=C[i][1]>C[i][2] and 4<=C[i][0]-C[i][1]<=26 and 8<=C[i][1]-C[i][2]<=44 and C[i][0]>56],key=lambda i:sum(C[i]))
def noise(a,b): n=(a*374761393+b*668265263)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return (n^(n>>16))&255
CX,CY,PAD=11,9,8                                                  # une feuille tous les CX x CY points, posee de travers ; elle peut depasser de PAD points
def turn(b,w,h):
    W,H=w*2+PAD*2,h*2+PAD; o=bytearray(W*H)
    def src(x,y):                                                  # le dessin d'origine sous ce point (0 : rien)
        x=(x-PAD)//2; y=(y-PAD)//2; return b[y*w+x] if 0<=x<w and 0<=y<h else 0
    def lum(c): r,g,bb=C[c]; return (r*3+g*5+bb*2)/10
    def flesh(c): return c and c<229 and lum(c)>=14
    # les feuilles dont le milieu est sur la bete, de la plus basse a la plus haute
    S=[]
    for j in range(-1,H//CY+2):
        for i in range(-1,W//CX+2):
            n=noise(i*7+3,j*13+5)*256+noise(i*31+11,j*17+7); x=i*CX+(n&7); y=j*CY+(n>>3&7); c=src(x,H-1-y)
            if flesh(c): S.append((n,x,y,((n>>6)%11-5)*2,(8+(n>>4)%4)*16,(9+(n>>9)%4)*16,lum(c)))
    S.sort()
    for y in range(H):
        for x in range(W):
            c=src(x,y)
            if c: o[y*W+x]=c if not flesh(c) else PAPER[max(0,min(len(PAPER)-1,int((lum(c)*.5+20)/256*len(PAPER))))]
    for n,cx,cy,k,SW,SH,L in S:
        for yy in range(cy-14,cy+15):
            for x in range(cx-14,cx+15):
                y=H-1-yy
                if not(0<=x<W and 0<=y<H): continue
                dx,dy=x-cx,yy-cy; u=dx*16+dy*k; v=dy*16-dx*k
                if abs(u)>=SW or abs(v)>=SH: continue
                c=src(x,y); l=lum(c) if flesh(c) else L*.8; t=112+l*.6+(n%5-2)*13      # chaque feuille a son age
                if u>SW-20 or v<20-SH: t-=74                                          # son ombre, a droite et en bas
                elif v>SH-18 or u<18-SW: t+=20                                        # la lumiere sur ses autres bords
                elif n%3==0 and int(SH-v)%56<16 and abs(u)<SW-40 and noise(int(u+SW)//34+n,int(SH-v)//56)>80: t-=58   # quelques mots, sur une feuille sur trois
                o[y*W+x]=PAPER[max(0,min(len(PAPER)-1,int(max(0,min(255,t))/256*len(PAPER))))]
    return W,H,bytes(o)
if __name__=='__main__':
    im=Image.new('RGB',(1700,330*len(sys.argv[2:])),(60,60,65)); y=5
    for f in sys.argv[2:]:
        d=open(f,'rb').read(); off=struct.unpack('>6I',d[34:58]); x=5
        for k in (2,3,4,1,0):
            p=62+off[k]; w,h=struct.unpack('>HH',d[p:p+4]); W,H,b=turn(d[p+12:p+12+w*h],w,h); q=Image.new('RGB',(W,H)); q.putdata([C[c] if c else (60,60,65) for c in b]); q=q.resize((int(W*2.2),int(H*2.2)),0); im.paste(q,(x,y)); x+=q.size[0]+10
        y+=330
    im.save(sys.argv[1]); print([C[i] for i in PAPER])
