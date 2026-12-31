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
# Letters painted by hand, one stroke of the brush after the other (Fabien: a computer's font is too clean for the wasteland, and its words stand too close)
def _c(cx,cy,rx,ry,a,b,n=12):
    import math
    return [(cx+rx*math.cos(math.radians(a+(b-a)*k/n)),cy+ry*math.sin(math.radians(a+(b-a)*k/n))) for k in range(n+1)]
BRUSH={'A':[[(0,1),(.48,0)],[(.48,0),(1,1)],[(.2,.66),(.82,.62)]],'B':[[(0,0),(0,1)],[(0,0)]+_c(.45,.24,.42,.24,-90,90)+[(0,.48)],[(0,.48)]+_c(.45,.74,.5,.26,-90,90)+[(0,1)]],'C':[_c(.55,.5,.55,.5,-45,-315,16)],
 'D':[[(0,0),(0,1)],[(0,0)]+_c(.35,.5,.62,.5,-90,90)+[(0,1)]],'E':[[(0,0),(0,1)],[(0,0),(.9,.02)],[(0,.48),(.7,.5)],[(0,1),(.95,.98)]],'F':[[(0,0),(0,1)],[(0,.02),(.92,0)],[(0,.47),(.7,.5)]],
 'G':[_c(.52,.5,.52,.5,-40,-345,16)+[(1,.55)],[(.55,.56),(1.02,.55)]],'H':[[(0,0),(.02,1)],[(.95,0),(.97,1)],[(0,.52),(.97,.48)]],'I':[[(.1,0),(.12,1)]],'J':[[(.7,0),(.7,.75)]+_c(.38,.75,.32,.25,0,170)],'K':[[(0,0),(0,1)],[(.88,0),(.05,.55)],[(.3,.42),(.95,1)]],
 'L':[[(0,0),(.02,1)],[(.02,.98),(.85,1)]],'M':[[(0,1),(.08,0)],[(.08,0),(.52,.72)],[(.52,.72),(.98,0)],[(.98,0),(1.05,1)]],'N':[[(0,1),(0,0)],[(0,0),(.88,1)],[(.88,1),(.9,0)]],'O':[_c(.5,.5,.52,.5,-100,265,18)],
 'P':[[(0,0),(0,1)],[(0,.02)]+_c(.45,.28,.46,.27,-90,90)+[(0,.56)]],'R':[[(0,0),(0,1)],[(0,.02)]+_c(.42,.26,.45,.25,-90,90)+[(0,.52)],[(.38,.52),(.95,1)]],'S':[_c(.47,.27,.42,.26,-25,-250,10)+_c(.45,.74,.46,.26,-75,160,12)],
 'T':[[(0,.03),(1,0)],[(.5,0),(.52,1)]],'U':[[(0,0),(0,.62)]+_c(.45,.62,.45,.38,180,0)+[(.92,0)]],'V':[[(0,0),(.48,1)],[(.48,1),(.98,0)]],'W':[[(0,0),(.26,1)],[(.26,1),(.55,.28)],[(.55,.28),(.84,1)],[(.84,1),(1.12,0)]],'Y':[[(0,0),(.48,.5)],[(.98,0),(.48,.5)],[(.48,.5),(.46,1)]],'Z':[[(0,.02),(.92,0)],[(.92,0),(0,1)],[(0,.98),(.95,1)]],
 '0':[_c(.5,.5,.48,.5,-95,270,18)],'1':[[(.12,.24),(.5,0)],[(.5,0),(.5,1)],[(.15,1),(.88,.98)]],'2':[_c(.46,.3,.44,.3,-165,25,10)+[(.02,.98)],[(.02,.98),(.95,1)]],'3':[_c(.42,.26,.42,.26,-160,85,10),_c(.42,.74,.48,.27,-85,155,10)],'4':[[(.62,0),(0,.66)],[(0,.66),(1,.64)],[(.68,.3),(.7,1)]],
 '5':[[(.88,0),(.12,.02)],[(.12,.02),(.08,.45)],[(.08,.45)]+_c(.42,.7,.48,.3,-80,150,12)],'6':[[(.78,.02),(.2,.45)],_c(.48,.7,.46,.3,-180,180,16)],'7':[[(0,.02),(.95,0)],[(.95,0),(.35,1)]],'8':[_c(.5,.26,.38,.25,-90,270,14),_c(.5,.74,.47,.26,-90,270,14)],'9':[_c(.48,.3,.44,.3,0,360,16),[(.92,.3),(.62,1)]]}
WIDE={'I':.22,'1':.5,'M':.82,'W':.86,'L':.52,'J':.5}
def typed(t,size,color,name='DejaVuSansCondensed-Bold.ttf'):   # the numbers of Loggerheads, Zero and the queue: Fabien likes them as they are, do not touch them
    f=font(size,name); x0,y0,x1,y1=f.getbbox(t); im=Image.new('RGBA',(x1-x0+2,y1-y0+2)); d=ImageDraw.Draw(im); d.fontmode='1'; d.text((1-x0,1-y0),t,font=f,fill=color+(255,)); return im
def word(t,size,color,name=None,brush=None,wild=1.0):
    """one line of text, painted: no two letters alike"""
    import math
    if name or t.strip() in ('1','2'): return typed(t,size,color,name or 'DejaVuSansCondensed-Bold.ttf')
    t=t.strip(); r=random.Random(sum((k+3)*ord(c) for k,c in enumerate(t))*7+size); H=size*.98 if size<20 else size*.80; b=brush or (max(1.55,H*.17) if size<20 else H*.17); Z=6; room=int(H*1.2*len(t))+40; m=Image.new('L',(room*Z,int((H*1.5+8)*Z)),0); d=ImageDraw.Draw(m); x=4.0; drift=0
    for c in t:
        if c==' ': x+=H*.72; continue
        g=BRUSH[c]; h=H*(1+r.uniform(-.07,.07)*wild); w=H*WIDE.get(c,.60)*(1+r.uniform(-.10,.10)*wild); drift=max(-1,min(1,drift+r.uniform(-.6,.6)*wild)); y=4+H*.12+drift*H*.035+r.uniform(-.3,.3)*wild; turn=math.radians(r.uniform(-4,4)*wild); lean_=r.uniform(-.05,.09)*wild
        for st in g:
            e=[(r.uniform(-.035,.035)*wild,r.uniform(-.03,.03)*wild) for _ in st]; pts=[]
            for (u,v),(du,dv) in zip(st,e):
                X=(u+du-(v-.5)*lean_)*w; Y=(v+dv)*h; pts.append((x+X*math.cos(turn)-(Y-h/2)*math.sin(turn),y+h/2+X*math.sin(turn)*.6+(Y-h/2)*math.cos(turn)))
            full=b*r.uniform(.86,1.14); n=0; L=sum(math.dist(p,q) for p,q in zip(pts,pts[1:])) or 1; run=0
            for p,q in zip(pts,pts[1:]):   # the brush is loaded at the start of a stroke and dry at its end
                k=max(1,int(math.dist(p,q)*2.5))
                for a in range(k+1):
                    f=(run+math.dist(p,q)*a/k)/L; rr=full*(1.10-.34*f+r.uniform(-.07,.07)*wild)/2; X=p[0]+(q[0]-p[0])*a/k; Y=p[1]+(q[1]-p[1])*a/k; d.ellipse(((X-rr)*Z,(Y-rr*.94)*Z,(X+rr)*Z,(Y+rr*.94)*Z),fill=255)
                run+=math.dist(p,q)
        x+=w+b*.9+H*.11*(1+r.uniform(-.3,.5)*wild)
    a=m.resize((m.width//Z,m.height//Z),Image.BOX); im=Image.new('RGBA',a.size); A=a.load(); o=im.load()
    for y in range(a.height):
        for q in range(a.width):
            if A[q,y]>112: o[q,y]=tuple(int(v*(1 if A[q,y]>200 else .88)) for v in color)+(255,)
    return im.crop(im.getbbox())
def board(lines,size,ink,wood,edge,rnd,pad=4,cross=None,age=.55,rust=None):   # age: 0 for a sign somebody still polishes
    ws=[word(l,size+(0 if l.strip() in ('1','2') else 1),ink) for l in lines]; tag=sum(map(ord,''.join(lines)));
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
# the same slab letters in relief as the GENERAL STORE of the game (Fabien), drawn here
RELIEF={'T':"######### ######### ##.###.## #..###..# ...###... ...###... ...###... ...###... ...###... ...###... ..#####.. ..#####..",
 'O':"..#####.. .#######. ###...### ###...### ###...### ###...### ###...### ###...### ###...### ###...### .#######. ..#####..",
 'W':"####.###.#### ####.###.#### .##..###..##. .##..###..##. .##.##.##.##. .##.##.##.##. .##.##.##.##. .####...####. ..###...###.. ..###...###.. ..##.....##.. ..##.....##..",
 'N':"####...#### ####...#### .####...##. .####...##. .##.##..##. .##.##..##. .##..##.##. .##..##.##. .##...####. .##...####. ####...###. ####....##.",
 'H':"#####.##### #####.##### .###...###. .###...###. .###...###. .#########. .#########. .###...###. .###...###. .###...###. #####.##### #####.#####",
 'A':"....###.... ....###.... ...#####... ...##.##... ...##.##... ..###.###.. ..##...##.. ..#######.. .#########. .##.....##. ####...#### ####...####",
 'P':"########.. #########. .###..#### .###...### .###...### .###..#### .########. .#######.. .###...... .###...... #####..... #####.....",
 'C':"..#####.## .########. ###...#### ###....### ###....... ###....... ###....... ###....... ###....### ###...#### .########. ..#####...",
 'E':"########## ########## .###....## .###....## .###.##... .######... .######... .###.##... .###....## .###....## ########## ##########",
 'L':"#####.... #####.... .###..... .###..... .###..... .###..... .###..... .###..... .###...## .###...## ######### #########"}
def relief(lines,seed=5):
    r=random.Random(seed); rows=[[RELIEF[c].split() for c in l] for l in lines]; wide=max(sum(len(g[0])+1 for g in l) for l in rows); im=Image.new('RGBA',(wide+3,len(rows)*15+3),(0,0,0,0))
    for layer in (1,0):   # the shadow on the wall first, then the letters
        for k,l in enumerate(rows):
            x=(wide-sum(len(g[0])+1 for g in l))//2
            for g in l:
                for y,row in enumerate(g):
                    for a,c in enumerate(row):
                        if c!='#': continue
                        if layer: [im.putpixel((x+a+q,k*15+y+q),(26,30,28,255)) for q in (1,2)]
                        else:
                            t=y/11; e=r.randint(-14,10); top=y==0 or g[y-1][a]!='#'; low=y==11 or g[y+1][a]!='#'; col=[int(u*(1-t)+v*t)+e+(16 if top else -26 if low else 0) for u,v in zip((176,170,160),(152,124,96))]; im.putpixel((x+a,k*15+y),tuple(max(0,min(255,z)) for z in col)+(255,))
                x+=len(g[0])+1
    return im
save(1633,lean(relief(['TOWN','HALL']),FRONT),dy=-52)
# save(1621,posts(lean(board([' 1 '],24,RED,(150,130,100),(80,62,44),R,4,(30,26,22)),FRONT),20))   # en volume maintenant : tools/planches.py
# save(1625,posts(lean(board([' 2 '],24,BLUE,(150,130,100),(80,62,44),R,4,(30,26,22)),FRONT),20))   # en volume maintenant : tools/planches.py
# save(1626,posts(lean(board(['PAY HERE','NO REFUNDS'],9,(150,30,20),(196,186,160),(80,62,44),R,4),FRONT),22))   # en volume maintenant : tools/planches.py
for id,n in ((357,1),(358,2),(488,3),(576,4),(1547,5),(577,6),(578,7),(579,8),(580,9),(1546,10)): save(id,ground(old(word(str(n),30,(214,208,190),'DejaVuSans-Bold.ttf'),id,{1:.38,10:.03}.get(n,.16),.1 if n==10 else .6,0)),dy=8)
for id,c in ((1627,BLUE),(1656,RED)): save(id,ground(old(Image.new('RGBA',(96,7),c+(255,)),id,.2,.6,0)),dy=6)
# save(1538,posts(lean(board(['IGUANA','ON A STICK'],9,(214,190,110),(96,34,24),(180,150,80),R,4),FRONT),18))   # en volume maintenant : tools/planches.py
# washing on a line, between two posts, along the pavement (the posts stand one behind the other: the line goes down to the right)
l=Image.new('RGBA',(96,56)); d=ImageDraw.Draw(l)
for x in (0,93): d.rectangle((x,2,x+2,55),fill=(98,76,52,255)); d.line((x+2,2,x+2,55),fill=(56,42,30,255))
for x in range(3,93): l.putpixel((x,8+int(5*(1-((x-48)/45)**2))),(150,140,120,255))
for x,w,h,c in ((9,15,24,(120,126,140)),(28,11,30,(74,84,110)),(43,18,20,(176,166,144)),(65,10,28,(112,70,48)),(78,12,18,(158,140,110))):
    for i in range(w):
        for j in range(h-(i*3%4)):
            k=R.uniform(.82,1.05)*(.8 if i%5==4 else 1); l.putpixel((x+i,10+int(5*(1-((x+i-48)/45)**2))+j),tuple(int(v*k) for v in c)+(255,))
save(322,lean(l,LEFT,.8))
# save(559,posts(lean(board(['REPAIRS','ANYTHING'],10,(196,206,214),(64,78,92),(120,130,138),R,4,rust=(118,58,26)),FRONT),20))   # en volume maintenant : tools/planches.py
for id,t,ink in ((582,'CLINIC',(170,40,32)),(851,'SUPPLY',(30,44,84))):   # enamel plates of the Vault, a blue edge and a yellow line
    q=board([t],9 if id==582 else 11,ink,(206,212,206),(44,64,120),random.Random(id),6,age=.4,rust=(118,58,26)); d=ImageDraw.Draw(q); d.rectangle((1,1,q.width-2,q.height-2),outline=(44,64,120,255)); d.line((3,q.height-4,q.width-4,q.height-4),fill=(214,176,40,255)); save(id,lean(q,FRONT),dy=-54)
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
# save('f26',posts(lean(board(['THE FUNFAIR','FREE ADMISSION'],12,(168,26,18),(204,176,92),(120,34,24),random.Random(26),5),FRONT),26))   # en volume maintenant : tools/planches.py
# save('f27',posts(lean(board(['3 THROWS','1 PRIZE'],9,(168,26,18),(204,176,92),(120,34,24),random.Random(27),4),FRONT),20))   # en volume maintenant : tools/planches.py
# save('f28',posts(lean(board(['LITTLE PAUL','WILL TUCK YOU IN'],8,(40,60,110),(204,176,92),(120,34,24),random.Random(28),4),FRONT),20))   # en volume maintenant : tools/planches.py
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
def melt(im,seed):   # three years of rain on soap: the joints close, the corners round off, some of it runs down, and dust sticks to what is wet
    r=random.Random(seed); m=noise(seed+3); w,h=im.size; a=im.load(); o=im.copy(); b=o.load(); solid=lambda x,y:0<=x<w and 0<=y<h and a[x,y][3]>200
    for y in range(h):
        for x in range(w):
            if not solid(x,y): continue
            near=[(x+i,y+j) for i in (-1,0,1) for j in (-1,0,1) if solid(x+i,y+j)]; k=.30+.45*m(x,y); mean=tuple(sum(a[q][c] for q in near)/len(near) for c in range(3)); b[x,y]=tuple(int(u*(1-k)+v*k) for u,v in zip(a[x,y][:3],mean))+(255,)
            if len(near)<=5 and not solid(x,y-1) and r.random()<.62: b[x,y]=(0,0,0,0)   # an edge that has gone
    a=o.copy().load(); im2=o.copy(); b=o.load()
    for _ in range(26):   # what ran down the front, thick at the top, and dried
        x=r.randrange(3,w-3); top=next((y for y in range(h) if a[x,y][3]>200),None)
        if top is None: continue
        y=top+r.randint(2,26); 
        if not (y<h and a[x,y][3]>200): continue
        c=a[x,y][:3]; n=r.randint(4,13)
        for q in range(n):
            for i in ((0,1) if q<n*.4 else (0,)):
                if x+i<w and y+q<h and a[x+i,y+q][3]>200: b[x+i,y+q]=mix(a[x+i,y+q][:3],tuple(min(255,int(v*1.06)) for v in c),.62-.03*q)+(255,)
    for y in range(h):
        for x in range(w):
            if b[x,y][3]<200: continue
            k=max(0,(m(x+40,y+9)-.44)*1.5)+max(0,(y/h-.55))*.42; b[x,y]=mix(b[x,y][:3],(96,80,58),min(.5,k))+(255,)
    return o
q=board(['WATER','OFFICE'],10,(206,214,220),(44,74,104),(150,160,166),random.Random(1886),5,age=.32,rust=(118,58,26)); save('f1873',lean(q,LEFT,.8),dx=-24,dy=-88)   # pose trois rangees plus bas que sa place a l'ecran : sinon les pans du mur d'adobe, que le moteur dessine apres, le recouvrent. Le Bureau des eaux de Depotville (Fabien), a cote de sa porte
# Depotville : le palais et le bureau de Ruth Maddox, chacun a cote de sa porte (Fabien). Le palais a ses lettres de platre, dans la pierre du mur ; la garnison, une plaque de tole vert armee.
save('f2694',lean(relief(['PALACE'],7),FRONT),dy=-84)   # pose trois rangees plus bas que sa place a l'ecran : les pans d'adobe se dessinent apres lui
q=board(['N C R','GARRISON'],10,(214,210,190),(66,76,52),(128,126,104),random.Random(2695),5,age=.34,rust=(122,62,28)); save('f2695',lean(q,FRONT),dy=-40)
save(360,grime(melt(soap(),360),360,None,.36))
if len(sys.argv)>2:
    im=Image.new('RGB',(900,420),(96,80,64)); x=y=8; m=0
    for id,i in made:
        i=i.resize((i.width*2,i.height*2),Image.NEAREST)
        if x+i.width>890: x=8; y+=m+16; m=0
        im.paste(i,(x,y+10),i); ImageDraw.Draw(im).text((x,y),str(id),fill=(255,255,0)); x+=max(i.width,30)+10; m=max(m,i.height)
    im.save(sys.argv[2])
