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
def board(lines,size,ink,wood,edge,rnd,pad=4,cross=None,age=.55,rust=None):   # age: 0 for a sign somebody still polishes
    ws=[word(l,size,ink) for l in lines]; tag=sum(map(ord,''.join(lines)));
    if age: ws=[old(i,tag+k,.006*age/.55,.4,0).crop((0,0,i.width,i.height)) for k,i in enumerate(ws)]
    w=max(i.width for i in ws)+pad*2; h=sum(i.height+2 for i in ws)+pad*2-2; im=Image.new('RGBA',(w,h),wood+(255,)); d=ImageDraw.Draw(im)
    for y in range(h):
        for x in range(w):
            k=rnd.uniform(.86,1.06)*(0.8 if y%7==6 else 1); im.putpixel((x,y),tuple(min(255,int(c*k)) for c in wood)+(255,))
    d.rectangle((0,0,w-1,h-1),outline=edge+(255,)); y=pad
    for i in ws: im.alpha_composite(i,((w-i.width)//2,y)); y+=i.height+2
    if cross: d.line((2,h-3,w-3,2),fill=cross+(255,),width=3); d.line((2,2,w-3,h-3),fill=cross+(255,),width=3)
    return grime(im,tag,rust,age) if age else im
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
# ---- time: paint that comes off in flakes and shows what is under it, runs below the letters, dirt that gathers in places
def noise(seed,z=1):
    r=random.Random(seed); g=[[r.random() for _ in range(64)] for _ in range(64)]
    def at(x,y,c):
        i,j=int(x//c),int(y//c); u,v=x/c-i,y/c-j; G=lambda a,b:g[b%64][a%64]; return (G(i,j)*(1-u)+G(i+1,j)*u)*(1-v)+(G(i,j+1)*(1-u)+G(i+1,j+1)*u)*v
    return lambda x,y:.42*at(x*z,y*z,9)+.33*at(x*z+31,y*z+17,4)+.25*at(x*z+5,y*z+43,2)
DIRT=(74,58,40)
def mix(c,d,k): return tuple(int(a*(1-k)+b*k) for a,b in zip(c,d))
def old(im,seed,lost=.17,dirt=.75,runs=6,under=None):   # lost: how much paint has gone; under: the colour below it (nothing: the wall)
    r=random.Random(seed); f,m=noise(seed,1.7),noise(seed+1); o=Image.new('RGBA',(im.width,im.height+10)); o.paste(im,(0,0)); a=o.load(); full=[[a[x,y][3]>127 for x in range(o.width)] for y in range(o.height)]
    ground=[(x,y) for y in range(im.height-1) for x in range(im.width) if full[y][x] and not full[y+1][x]]
    vals=sorted(f(x,y) for y in range(im.height) for x in range(im.width) if full[y][x]); 
    if not vals: return im
    low=vals[int(len(vals)*lost)]; thin=vals[min(len(vals)-1,int(len(vals)*(lost*1.6)))]
    for y in range(im.height):
        for x in range(im.width):
            if not full[y][x]: continue
            edge=any(not(0<=x+i<o.width and 0<=y+j<o.height and full[y+j][x+i]) for i,j in ((1,0),(-1,0),(0,1),(0,-1))); n=f(x,y)-(.05 if edge else 0); c=a[x,y][:3]
            if n<low or n<thin and (x+y)%2: a[x,y]=(under+(255,)) if under else (0,0,0,0); continue
            k=.12+max(0,min(.88,(m(x,y)-.42)*3))*dirt; c=mix(c,DIRT,k); g=r.uniform(.84,1.06); a[x,y]=tuple(min(255,int(v*g)) for v in c)+(255,)
    for x,y in r.sample(ground,min(runs,len(ground))):   # what ran when it was painted, or when it rained
        c=mix(im.getpixel((x,y))[:3],DIRT,.45)
        for q in range(1,r.randint(3,9)):
            if y+q<o.height and a[x,y+q][3]<128 and r.random()<.86: a[x,y+q]=c+(255,)
    return o
def grime(im,seed,rust=None,amount=.55):   # a board or a plate: dirt from the bottom and in patches, the edges chipped, streaks of rust below the nails
    r=random.Random(seed); m,f=noise(seed+7),noise(seed+8); a=im.load(); w,h=im.size
    for y in range(h):
        for x in range(w):
            if a[x,y][3]<128: continue
            k=min(.85,max(0,(m(x,y)-.40)*2.6)*amount+max(0,(y/h-.62))*.7*amount); a[x,y]=mix(a[x,y][:3],DIRT,k)+(255,)
            if min(x,y,w-1-x,h-1-y)==0 and f(x,y)<.42: a[x,y]=(0,0,0,0)
    for _ in range(3):   # scratches
        x,y=r.randrange(w),r.randrange(h)
        for q in range(r.randint(5,12)):
            if 0<=x+q<w and 0<=y+q//3<h and a[x+q,y+q//3][3]>127: a[x+q,y+q//3]=mix(a[x+q,y+q//3][:3],(40,32,26),.5)+(255,)
    if rust:
        for x in (3,w-4):
            for y in range(2,min(h-1,2+r.randint(8,14))):
                for i in (0,1):
                    if x+i<w and r.random()<.8: a[x+i,y]=mix(a[x+i,y][:3],rust,.75-.04*y)+(255,)
    return im
RED,BLUE,WHITE=(168,44,30),(52,84,168),(206,202,190)
save(1630,lean(old(rimmed(word('1',46,(200,40,26),'DejaVuSans-Bold.ttf'),(224,216,196)),5,.07,.5),LEFT,.8),dy=-48)
save(1631,lean(old(rimmed(word('2',48,(48,82,168),'DejaVuSans-Bold.ttf'),(190,180,158)),2),FRONT),dy=-32)
for slot,n in ((1879,'3'),(1881,'5')): save('f%d'%slot,lean(old(rimmed(word(n,46,(176,44,30),'DejaVuSans-Bold.ttf'),(190,180,158)),slot),LEFT,.8),dy=-48)
for slot,n in ((1880,'4'),(1882,'6')): save('f%d'%slot,lean(old(rimmed(word(n,48,(48,82,168),'DejaVuSans-Bold.ttf'),(190,180,158)),slot),FRONT),dy=-32)   # the other houses of Loggerheads
save(1632,lean(old(word('0',50,WHITE,'DejaVuSans-Bold.ttf'),1632,.2,.8),FRONT),dy=-30)
save(1633,lean(board(['TOWN HALL'],11,(222,196,120),(58,40,28),(150,120,60),R,5,age=.18),FRONT),dy=-52)   # somebody polishes it
save(1621,posts(lean(board([' 1 '],24,RED,(150,130,100),(80,62,44),R,4,(30,26,22)),FRONT),20))
save(1625,posts(lean(board([' 2 '],24,BLUE,(150,130,100),(80,62,44),R,4,(30,26,22)),FRONT),20))
save(1626,posts(lean(board(['PAY HERE','NO REFUNDS'],9,(150,30,20),(196,186,160),(80,62,44),R,4),FRONT),22))
for id,n in ((357,1),(358,2),(488,3),(576,4),(1547,5),(577,6),(578,7),(579,8),(580,9),(1546,10)): save(id,ground(old(word(str(n),30,(214,208,190),'DejaVuSans-Bold.ttf'),id,{1:.38,10:.03}.get(n,.16),.1 if n==10 else .6,0)),dy=8)
for id,c in ((1627,BLUE),(1656,RED)): save(id,ground(old(Image.new('RGBA',(96,7),c+(255,)),id,.2,.6,0)),dy=6)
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
save(559,posts(lean(board(['REPAIRS','ANYTHING'],10,(196,206,214),(64,78,92),(120,130,138),R,4,rust=(118,58,26)),FRONT),20))
for id,t,ink in ((582,'CLINIC',(170,40,32)),(851,'SUPPLY',(30,44,84))):   # enamel plates of the Vault, a blue edge and a yellow line
    q=board([t],11,ink,(206,212,206),(44,64,120),random.Random(id),6,age=.4,rust=(118,58,26)); d=ImageDraw.Draw(q); d.rectangle((1,1,q.width-2,q.height-2),outline=(44,64,120,255)); d.line((3,q.height-4,q.width-4,q.height-4),fill=(214,176,40,255)); save(id,lean(q,FRONT),dy=-54)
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
# the stands of the Funfair: f + a place of scenery.lst that nothing uses (Drawn.cs)
save('f26',posts(lean(board(['THE FUNFAIR','FREE ADMISSION'],12,(168,26,18),(204,176,92),(120,34,24),random.Random(26),5),FRONT),26))
save('f27',posts(lean(board(['3 THROWS','1 PRIZE'],9,(168,26,18),(204,176,92),(120,34,24),random.Random(27),4),FRONT),20))
save('f28',posts(lean(board(['LITTLE PAUL','WILL TUCK YOU IN'],8,(40,60,110),(204,176,92),(120,34,24),random.Random(28),4),FRONT),20))
# a small bunch of flowers, tied with a rag
f=Image.new('RGBA',(26,24)); d=ImageDraw.Draw(f)
for x0,y0,x1,y1 in ((12,21,5,8),(13,21,12,5),(13,21,20,8),(12,21,8,11),(13,21,17,11)): d.line((x0,y0,x1,y1),fill=(62,92,40,255))
for x,y,c in ((5,7,(196,50,40)),(12,4,(214,184,60)),(20,7,(206,200,190)),(8,11,(214,184,60)),(17,11,(196,50,40)),(13,9,(206,200,190))): d.ellipse((x-2,y-2,x+2,y+2),fill=c+(255,)); d.point((x,y),fill=(90,60,24,255))
d.rectangle((10,16,15,18),fill=(150,132,104,255)); save(359,f)
# Barnabe's wall of soap, bar by bar: each has a top, a front (along x: 4 right, 1 up) and an end (along y: 4 left, 3 up), so that the wall is as thick as a wall (Fabien: flat, no depth)
def soap():
    im=Image.new('RGBA',(120,96)); d=ImageDraw.Draw(im); r=random.Random(360); col=[(214,206,184),(196,186,160),(206,176,164),(178,190,172),(222,216,200),(186,180,176)]
    X,Y=34,84; L,T,H=9,8,5; N,D,R=8,2,6; shade=lambda c,k:tuple(max(0,min(255,int(v*k))) for v in c)+(255,)
    at=lambda a,b,z:(X+a-b*.8,Y-a*.25-b*.6-z)   # a along the front, b towards the back, z up
    d.polygon([at(-2,-5,0),at(N*L+3,-5,0),at(N*L+3,0,0),at(-2,0,0)],fill=(34,28,22,150))
    for z in range(R):
        for b in range(D-1,-1,-1):
            for a in range(N,-1,-1):
                a0=a*L-(L//2 if (z+b)%2 else 0); a1=min(N*L,a0+L); a0=max(0,a0)
                if a1-a0<2: continue
                if z==R-1 and (a in (0,3,6,7) or r.random()<.25): continue      # the top row is not finished
                if z==R-2 and b==0 and a in (6,7): continue
                c=r.choice(col); u=r.uniform(.86,1.04); b0,b1=b*T,b*T+T-.6; h0,h1=z*H,z*H+H-.4
                d.polygon([at(a0,b0,h1),at(a1,b0,h1),at(a1,b1,h1),at(a0,b1,h1)],fill=shade(c,u*1.08)); d.polygon([at(a0,b0,h0),at(a1,b0,h0),at(a1,b0,h1),at(a0,b0,h1)],fill=shade(c,u*.84)); d.polygon([at(a0,b0,h0),at(a0,b1,h0),at(a0,b1,h1),at(a0,b0,h1)],fill=shade(c,u*.58))
                d.line([at(a0,b0,h0),at(a1,b0,h0)],fill=shade(c,.5)); d.line([at(a1,b0,h0),at(a1,b0,h1)],fill=shade(c,.56)); d.line([at(a0,b0,h1),at(a1,b0,h1)],fill=shade(c,1.0))
    return im.crop(im.getbbox())
save(360,grime(soap(),360,None,.3))
if len(sys.argv)>2:
    im=Image.new('RGB',(900,420),(96,80,64)); x=y=8; m=0
    for id,i in made:
        i=i.resize((i.width*2,i.height*2),Image.NEAREST)
        if x+i.width>890: x=8; y+=m+16; m=0
        im.paste(i,(x,y+10),i); ImageDraw.Draw(im).text((x,y),str(id),fill=(255,255,0)); x+=max(i.width,30)+10; m=max(m,i.height)
    im.save(sys.argv[2])
