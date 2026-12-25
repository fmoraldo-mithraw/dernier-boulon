#!/usr/bin/env python3
"""Plans de ville et étiquettes de la carte du monde -> art/*.frm (anglais) et art/french/*.frm.
Usage : tools/townmap.py color.pal   (les vues work/shots/z0..z5.png viennent de ./build.sh)"""
import sys,struct,random,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps,ImageChops
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
raw=open(sys.argv[1],'rb').read()[:768]; pal=[(b*4 if b<64 else 0) for b in raw]
P=Image.new('P',(1,1)); P.putpalette(pal[:229*3]+[pal[0],pal[1],pal[2]]*27)
def frm(im,path):
    q=im.convert('RGB').quantize(palette=P,dither=Image.Dither.FLOYDSTEINBERG); d=bytearray(q.tobytes())
    for i,b in enumerate(d):
        if b==0 or b>228: d[i]=207 if 207<229 else 1
    w,h=im.size; f=bytearray(62+12+len(d)); struct.pack_into('>IHH',f,0,4,10,1); f[4:10]=struct.pack('>HHH',10,1,1)[0:6]
    f[0:4]=struct.pack('>I',4); f[4:6]=struct.pack('>H',10); f[6:8]=struct.pack('>H',0); f[8:10]=struct.pack('>H',1); f[0x3A:0x3E]=struct.pack('>I',12+len(d)); f[0x3E:0x4A]=struct.pack('>HHIhh',w,h,len(d),0,0); f[0x4A:]=d
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'wb').write(f); q.convert('RGB').save('work/shots/'+os.path.basename(path)[:-4]+('_fr' if 'french' in path else '')+'.png')
D='/usr/share/fonts/truetype/dejavu/'
def font(n,s): return ImageFont.truetype(D+n,s)
random.seed(47)
def noise(w,h,lo,hi,blur):
    n=Image.frombytes('L',(w,h),bytes(random.randrange(lo,hi) for _ in range(w*h))); return n.filter(ImageFilter.GaussianBlur(blur))
def photo(path):
    im=Image.open(path).convert('RGB').crop((120,60,1400,840)); im=ImageOps.autocontrast(im.convert('L'),cutoff=1); im=ImageOps.colorize(im,(26,18,10),(222,196,150),mid=(120,96,66)).resize((248,151),Image.LANCZOS)
    f=Image.new('RGB',(264,167),(206,192,164)); f.paste(im,(8,8)); return f
def town(name,a,b,title,la,lb,path):
    W=Image.composite(Image.new('RGB',(450,450),(92,68,44)),Image.new('RGB',(450,450),(58,40,26)),noise(450,450,60,196,3)); d=ImageDraw.Draw(W)          # une table en bois
    for y in range(0,450,56): d.line((0,y,450,y),fill=(30,20,12),width=2); d.line((0,y+2,450,y+2),fill=(110,84,56))
    s=Image.new('L',(450,450),0); pg=[(random.randrange(18,24)+x,22+random.randrange(-2,3)) for x in range(0,406,14)]+[(428+random.randrange(-2,3),y) for y in range(24,430,14)]+[(x,430+random.randrange(-2,3)) for x in range(426,20,-14)]+[(22+random.randrange(-2,3),y) for y in range(430,24,-14)]
    ImageDraw.Draw(s).polygon(pg,fill=255); W.paste((14,10,6),(6,8),s.filter(ImageFilter.GaussianBlur(5)).point(lambda v:v*2//3))
    paper=Image.composite(Image.new('RGB',(450,450),(196,172,128)),Image.new('RGB',(450,450),(158,130,88)),noise(450,450,40,216,9)); pd=ImageDraw.Draw(paper)
    for x in (156,292): pd.line((x,20,x,432),fill=(140,114,76)); pd.line((x+1,20,x+1,432),fill=(210,190,150))
    pd.ellipse((330,38,412,120),outline=(128,92,52),width=4); pd.ellipse((334,42,408,116),outline=(150,116,74))                                # une tasse a laissé sa trace
    W.paste(paper,(0,0),s); d=ImageDraw.Draw(W)
    d.text((42,32),title,font=font('DejaVuSerifCondensed-Bold.ttf',26),fill=(62,34,18)); d.line((42,66,42+d.textlength(title,font=font('DejaVuSerifCondensed-Bold.ttf',26)),67),fill=(62,34,18),width=2)
    d.line((160,150,215,235,290,320),fill=(110,40,24),width=3,joint='curve')
    for im,(x,y),r in ((photo(a),(28,78),3),(photo(b),(158,246),-4)):
        m=Image.new('L',im.size,255).rotate(r,expand=True,resample=Image.BICUBIC); im=im.rotate(r,expand=True,resample=Image.BICUBIC); W.paste((40,28,18),(x+4,y+5),m.filter(ImageFilter.GaussianBlur(3)).point(lambda v:v//2)); W.paste(im,(x,y),m)
        t=Image.new('RGB',(54,16),(214,204,170)).rotate(-28,expand=True); tm=Image.new('L',(54,16),170).rotate(-28,expand=True); W.paste(t,(x-14,y-4),tm)
    f=font('DejaVuSans-Oblique.ttf',14); d=ImageDraw.Draw(W); d.text((296,140),la,font=f,fill=(52,28,14)); d.text((44,340),lb,font=f,fill=(52,28,14))
    frm(W,path)
def label(text,path):
    s=13; f=font('DejaVuSansCondensed-Bold.ttf',s)
    while f.getlength(text)>76: s-=1; f=font('DejaVuSansCondensed-Bold.ttf',s)
    W=Image.new('RGB',(82,18),(24,48,96)); d=ImageDraw.Draw(W); d.rectangle((0,0,81,17),outline=(14,28,60)); b=d.textbbox((0,0),text,font=f); d.text(((82-(b[2]-b[0]))/2-b[0],(18-(b[3]-b[1]))/2-b[1]),text,font=f,fill=(176,196,226)); frm(W,path)
z='work/shots/z%d.png'
for path,k in (('art/',1),('art/french/',0)):
    for n,a,t,l1,l2 in (('twnboul',0,('Dernier Boulon','Last Bolt'),('Grand-rue','Main street'),('Les Rivets','The Rivets')),('twnvisv',2,('Vis-à-Vis','Loggerheads'),('La route','The road'),('Le Zéro','The Zero')),('twnprov',4,('Providence','Providence'),('Le village','The village'),('Les Pas-Encore','The Not-Yets'))): random.seed(a); town(n,z%a,z%(a+1),t[k],l1[k],l2[k],path+n+'.frm')
    for n,t in (('wm_boul',('DERNIER BOULON','LAST BOLT')),('wm_abr47',('ABRI 47','VAULT 47')),('wm_bonne',('BONNE-ENTENTE','GOODWILL')),('wm_visav',('VIS-A-VIS','LOGGERHEADS')),('wm_provi',('PROVIDENCE','PROVIDENCE')),('wm_peage',('LE PEAGE','TOLLHOUSE')),('wm_bunkr',('BUNKER','BUNKER')),('wm_neufc',('NEUF-CENTS','NINE HUNDRED'))): label(t[k],path+n+'.frm')
