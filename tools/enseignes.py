#!/usr/bin/env python3
# Dessine les enseignes et objets du mod dans art/signs/NUMERO.frm : NUMERO est un decor du jeu dont le dessin est "unused art" (town libres).
# usage : tools/enseignes.py color.pal [planche.png]
import sys,os,struct,random
from PIL import Image,ImageDraw,ImageFont
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art','signs'); os.makedirs(OUT,exist_ok=True)
raw=open(sys.argv[1],'rb').read()[:768]; PAL=[tuple(min(255,raw[i*3+k]*4) for k in range(3)) for i in range(256)]
F='/usr/share/fonts/truetype/dejavu/'; font=lambda s,n='DejaVuSansCondensed-Bold.ttf':ImageFont.truetype(F+n,s)
near={}
def ix(c):
    if c not in near: near[c]=min((i for i in range(1,229) if max(PAL[i])<253 or min(PAL[i])>200),key=lambda i:sum((a-b)**2 for a,b in zip(PAL[i],c)))
    return near[c]
made=[]
def save(id,im,dx=0,dy=0):
    im=im.convert('RGBA'); im=im.crop(im.getbbox()); w,h=im.size; px=im.load(); data=bytes(ix(px[x,y][:3]) if px[x,y][3]>127 else 0 for y in range(h) for x in range(w))
    b=struct.pack('>IHHH6h6h6II',4,10,0,1,*([dx]*6),*([dy]*6),*([0]*6),12+len(data))+struct.pack('>HHIhh',w,h,len(data),0,0)+data
    open(os.path.join(OUT,'%s.frm'%id),'wb').write(b); made.append((id,im))
def lean(im,slope,narrow=1.0):   # a wall seen from the side: each column goes down by slope
    if narrow!=1: im=im.resize((max(1,round(im.width*narrow)),im.height),Image.LANCZOS)
    s=im.load(); o=Image.new('RGBA',(im.width,im.height+int(abs(slope)*im.width)+2)); t=o.load(); off=int(-slope*im.width) if slope<0 else 0
    for x in range(im.width):
        for y in range(im.height):
            if s[x,y][3]>127: t[x,y+off+int(slope*x)]=s[x,y][:3]+(255,)
    return o
FRONT,LEFT=-0.25,0.75
def worn(im,lost,rnd):
    p=im.load()
    for y in range(im.height):
        for x in range(im.width):
            if p[x,y][3]>127:
                if rnd.random()<lost: p[x,y]=(0,0,0,0)
                else:
                    k=rnd.uniform(.72,1.05); p[x,y]=tuple(min(255,int(c*k)) for c in p[x,y][:3])+(255,)
    return im
def rimmed(im,c):   # a pale edge around painted letters, so that they show on brick
    o=Image.new('RGBA',(im.width+4,im.height+4)); m=Image.new('RGBA',im.size,c+(255,)); a=im.getchannel('A')
    for dx in range(5):
        for dy in range(5):
            if (dx-2)**2+(dy-2)**2<=5: o.paste(m,(dx,dy),a)
    o.alpha_composite(im,(2,2)); return o
def word(t,size,color,name='DejaVuSansCondensed-Bold.ttf'):
    f=font(size,name); x0,y0,x1,y1=f.getbbox(t); im=Image.new('RGBA',(x1-x0+2,y1-y0+2)); d=ImageDraw.Draw(im); d.fontmode='1'; d.text((1-x0,1-y0),t,font=f,fill=color+(255,)); return im
def board(lines,size,ink,wood,edge,rnd,pad=4,cross=None):
    ws=[word(l,size,ink) for l in lines]; w=max(i.width for i in ws)+pad*2; h=sum(i.height+2 for i in ws)+pad*2-2; im=Image.new('RGBA',(w,h),wood+(255,)); d=ImageDraw.Draw(im)
    for y in range(h):
        for x in range(w):
            k=rnd.uniform(.86,1.06)*(0.8 if y%7==6 else 1); im.putpixel((x,y),tuple(min(255,int(c*k)) for c in wood)+(255,))
    d.rectangle((0,0,w-1,h-1),outline=edge+(255,)); y=pad
    for i in ws: im.alpha_composite(i,((w-i.width)//2,y)); y+=i.height+2
    if cross: d.line((2,h-3,w-3,2),fill=cross+(255,),width=3); d.line((2,2,w-3,h-3),fill=cross+(255,),width=3)
    return im
def posts(im,leg,color=(92,70,48)):   # a leaning board on two legs
    o=Image.new('RGBA',(im.width,im.height+leg)); d=ImageDraw.Draw(o)
    for x in (4,im.width-6):
        low=max(y for y in range(im.height) if im.getpixel((x,y))[3]>127); d.rectangle((x,low,x+2,low+leg),fill=color+(255,)); d.line((x+2,low,x+2,low+leg),fill=(54,40,28,255))
    o.alpha_composite(im); return o
def ground(im,k=0.5):   # laid on the ground: x runs up to the right, y down to the right
    s=im.load(); pts={}; W=im.width; H=im.height; o=Image.new('RGBA',(int(W+H*0.8)+4,int(W*0.25+H*0.6)+6)); t=o.load()
    for y2 in range(o.height):
        for x2 in range(o.width):
            X=x2; Y=y2-W*0.25-1; v=(Y+0.25*X)/(0.6+0.25*0.8); u=X-0.8*v
            if 0<=u<W and 0<=v<H and s[int(u),int(v)][3]>127: t[x2,y2]=s[int(u),int(v)][:3]+(255,)
    return o
R=random.Random(47)
RED,BLUE,WHITE=(168,44,30),(52,84,168),(206,202,190)
save(1630,worn(lean(rimmed(word('1',46,(196,44,28),'DejaVuSans-Bold.ttf'),(222,214,196)),LEFT,.8),.05,R),dy=-52)
save(1631,worn(lean(rimmed(word('2',48,(48,88,190),'DejaVuSans-Bold.ttf'),(222,214,196)),FRONT),.05,R),dy=-36)
save(1632,worn(lean(word('0',50,WHITE,'DejaVuSans-Bold.ttf'),FRONT),.12,R),dy=-34)
save(1633,lean(board(['TOWN HALL'],11,(222,196,120),(58,40,28),(150,120,60),R,5),FRONT),dy=-52)
save(1621,posts(lean(board([' 1 '],24,RED,(150,130,100),(80,62,44),R,4,(30,26,22)),FRONT),20))
save(1625,posts(lean(board([' 2 '],24,BLUE,(150,130,100),(80,62,44),R,4,(30,26,22)),FRONT),20))
save(1626,posts(lean(board(['PAY HERE','NO REFUNDS'],9,(150,30,20),(196,186,160),(80,62,44),R,4),FRONT),22))
for id,n in ((357,1),(358,2),(488,3),(576,4),(1547,5),(577,6),(578,7),(579,8),(580,9),(1546,10)): save(id,worn(ground(word(str(n),30,(214,208,190),'DejaVuSans-Bold.ttf')),.16,R),dy=8)
for id,c in ((1627,BLUE),(1656,RED)): save(id,worn(ground(Image.new('RGBA',(96,7),c+(255,))),.22,R),dy=6)
save(1538,posts(lean(board(['IGUANA','ON A STICK'],9,(214,190,110),(96,34,24),(180,150,80),R,4),FRONT),18))
# washing on a line, between two posts, along the pavement (the posts stand one behind the other: the line goes down to the right)
l=Image.new('RGBA',(96,56)); d=ImageDraw.Draw(l)
for x in (0,93): d.rectangle((x,2,x+2,55),fill=(98,76,52,255)); d.line((x+2,2,x+2,55),fill=(56,42,30,255))
for x in range(3,93): l.putpixel((x,8+int(5*(1-((x-48)/45)**2))),(150,140,120,255))
for x,w,h,c in ((9,15,24,(120,126,140)),(28,11,30,(74,84,110)),(43,18,20,(176,166,144)),(65,10,28,(112,70,48)),(78,12,18,(158,140,110))):
    for i in range(w):
        for j in range(h-(i*3%4)):
            k=R.uniform(.82,1.05)*(.8 if i%5==4 else 1); l.putpixel((x+i,10+int(5*(1-((x+i-48)/45)**2))+j),tuple(int(v*k) for v in c)+(255,))
save(322,lean(l,LEFT,.8))
save(559,posts(lean(board(['REPAIRS','ANYTHING'],10,(196,206,214),(64,78,92),(120,130,138),R,4),FRONT),20))
for id,t,ink in ((582,'CLINIC',(170,40,32)),(851,'SUPPLY',(30,44,84))):   # enamel plates of the Vault, a blue edge and a yellow line
    q=board([t],11,ink,(206,212,206),(44,64,120),random.Random(id),6); d=ImageDraw.Draw(q); d.rectangle((1,1,q.width-2,q.height-2),outline=(44,64,120,255)); d.line((3,q.height-4,q.width-4,q.height-4),fill=(214,176,40,255)); save(id,lean(q,FRONT),dy=-54)
# the post of the Tollhouse, and the rope that goes over whoever is tied to it (drawn one hex in front of him, lifted to the height of his chest)
q=Image.new('RGBA',(16,86)); d=ImageDraw.Draw(q)
for y in range(82):
    for x in range(4,12):
        k=R.uniform(.8,1.08)*(1.15 if x<6 else .72 if x>9 else 1)*(.75 if (y*7+x*3)%23==0 else 1); q.putpixel((x,y),tuple(min(255,int(v*k)) for v in (76,66,54))+(255,))
d.polygon([(3,0),(8,-3),(12,0)],fill=(92,82,68,255)); d.ellipse((1,78,14,85),fill=(40,34,28,255)); d.rectangle((4,74,11,81),fill=(60,52,42,255)); save(896,q,dx=15,dy=9)
q=Image.new('RGBA',(30,34)); d=ImageDraw.Draw(q)
for y in (4,8,18):
    for t in range(2): d.arc((5,y-3+t,22,y+3+t),15,165,fill=((116,102,76),(64,54,40))[t]+(255,))
d.line((20,18,22,27),fill=(94,82,60,255)); save(897,q,dx=-16,dy=-28)
# the boot of the widow's husband
b=Image.new('RGBA',(22,24)); d=ImageDraw.Draw(b); d.polygon([(4,1),(12,1),(12,12),(19,15),(20,20),(3,20),(4,12)],fill=(84,54,32,255)); d.rectangle((3,20,20,22),fill=(34,26,20,255)); d.line((4,1,12,1),fill=(140,98,62,255)); d.line((5,3,5,18),fill=(116,78,48,255)); d.line((12,3,12,12),fill=(54,34,22,255))
for y in (4,7,10): d.line((8,y,12,y),fill=(178,150,108,255))
save(1634,b)
# the stands of the Funfair: f + a place of scenery.lst that nothing uses (Drawn.cs)
save('f26',posts(lean(board(['THE FUNFAIR','FREE ADMISSION'],12,(168,26,18),(204,176,92),(120,34,24),random.Random(26),5),FRONT),26))
save('f27',posts(lean(board(['3 THROWS','1 PRIZE'],9,(168,26,18),(204,176,92),(120,34,24),random.Random(27),4),FRONT),20))
save('f28',posts(lean(board(['LITTLE PAUL','WILL TUCK YOU IN'],8,(40,60,110),(204,176,92),(120,34,24),random.Random(28),4),FRONT),20))
# a small bunch of flowers, tied with a rag
f=Image.new('RGBA',(26,24)); d=ImageDraw.Draw(f)
for x0,y0,x1,y1 in ((12,21,5,8),(13,21,12,5),(13,21,20,8),(12,21,8,11),(13,21,17,11)): d.line((x0,y0,x1,y1),fill=(62,92,40,255))
for x,y,c in ((5,7,(196,50,40)),(12,4,(214,184,60)),(20,7,(206,200,190)),(8,11,(214,184,60)),(17,11,(196,50,40)),(13,9,(206,200,190))): d.ellipse((x-2,y-2,x+2,y+2),fill=c+(255,)); d.point((x,y),fill=(90,60,24,255))
d.rectangle((10,16,15,18),fill=(150,132,104,255)); save(359,f)
# Barnabe's wall of soap: rows of little pale bricks
s=Image.new('RGBA',(66,34)); d=ImageDraw.Draw(s); col=[(214,206,184),(196,186,160),(206,176,164),(178,190,172),(222,216,200),(186,180,176)]
for r in range(6):
    for c in range(9):
        if r==0 and c in (2,5,6): continue
        x=c*8-(4 if r%2 else 0); q=R.choice(col); d.rectangle((max(0,x),r*5+2,min(65,x+7),r*5+6),fill=q+(255,)); d.line((max(0,x),r*5+6,min(65,x+7),r*5+6),fill=tuple(int(v*.6) for v in q)+(255,)); d.line((min(65,x+7),r*5+2,min(65,x+7),r*5+6),fill=tuple(int(v*.7) for v in q)+(255,))
w=lean(s,FRONT); w=w.crop(w.getbbox()); o=Image.new('RGBA',(w.width+10,w.height+8)); d=ImageDraw.Draw(o); h=w.height; d.polygon([(0,h-2),(w.width-1,h-18),(w.width+8,h-13),(9,h+3)],fill=(34,28,22,255)); o.alpha_composite(w); save(360,o)
if len(sys.argv)>2:
    im=Image.new('RGB',(900,420),(96,80,64)); x=y=8; m=0
    for id,i in made:
        i=i.resize((i.width*2,i.height*2),Image.NEAREST)
        if x+i.width>890: x=8; y+=m+16; m=0
        im.paste(i,(x,y+10),i); ImageDraw.Draw(im).text((x,y),str(id),fill=(255,255,0)); x+=max(i.width,30)+10; m=max(m,i.height)
    im.save(sys.argv[2])
