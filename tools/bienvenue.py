# Le panneau d'accueil de Dépôtville : seulement la peinture, faite par nous. Le cadre rouillé et les pieds sont ceux du panneau de la RNC
# (ncrbill.frm) ; src/Drawn.cs pose cette peinture dessus à la fabrication, donc aucun dessin du jeu n'entre dans git.
#   python3 tools/bienvenue.py [bienvenue|vitrine] color.pal [apercu.png ncrbill.frm]   -> art/depot/<nom>.frm
import sys,os,struct,random,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
NAME=sys.argv.pop(1) if len(sys.argv)>1 and sys.argv[1] in('bienvenue','vitrine') else 'bienvenue'
PAL=[tuple(min(255,c*4) for c in open(sys.argv[1],'rb').read()[i*3:i*3+3]) for i in range(256)]
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art','depot'); os.makedirs(OUT,exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf'; N='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'; R=random.Random(1077); Z=6; W,H=142,63      # la surface peinte, à plat, dessinée six fois plus grande
CREAM,RED,DARK,BEAR,GREEN=(214,204,172),(150,34,24),(40,32,26),(104,66,36),(88,98,52)
im=Image.new('RGB',(W*Z,H*Z),CREAM); d=ImageDraw.Draw(im); z=lambda *p:[(x*Z,y*Z) for x,y in p]
def text(t,x,y,h,c,wide=1.0,track=0):       # x,y : coin en haut à gauche ; h : hauteur des capitales
    f=ImageFont.truetype(F,int(h*Z/.73)); x*=Z
    for ch in t:
        l,a,r,b=f.getbbox(ch); w=max(1,r-l); g=Image.new('L',(w+4,int(h*Z)+4)); ImageDraw.Draw(g).text((2-l,2-f.getbbox('H')[1]),ch,font=f,fill=255); g=g.resize((int(g.width*wide),g.height)); 
        if ch!=' ': im.paste(c,(int(x),int(y*Z)-2),g)
        x+=(w if ch!=' ' else h*Z*.45)*wide+(h*.16+track)*Z
    return x/Z
def star(cx,cy,r,c): d.polygon(z(*[(cx+(r if k%2==0 else r*.4)*math.sin(k*math.pi/5),cy-(r if k%2==0 else r*.4)*math.cos(k*math.pi/5)) for k in range(10)]),fill=c)
if NAME=='bienvenue':
    # l'ours de la République, sur son herbe
    bear=[(0,24),(3,18),(9,14),(12,9),(16,8),(18,11),(27,10),(37,5),(49,8),(62,7),(76,9),(88,14),(95,23),(97,34),(95,44),(98,53),(86,54),(83,44),(79,38),(74,41),(76,53),(65,54),(62,42),(50,42),(39,41),(37,49),(39,55),(26,55),(24,43),(20,37),(17,45),(16,54),(5,54),(8,47),(9,38),(11,31),(7,29),(2,28)]
    bx,by,k=95,3.2,.39; d.polygon(z(*[(bx-3,by+19.5),(bx+20,by+18.6),(bx+42,by+20),(bx+40,by+22),(bx+20,by+22.4),(bx-1,by+22)]),fill=GREEN)
    d.polygon(z(*[(bx+x*k,by+y*k*.95) for x,y in bear]),fill=BEAR); d.line(z((bx+19*k,by+20*k),(bx+60*k,by+17*k),(bx+84*k,by+20*k)),fill=(132,88,50),width=Z)
    star(11,12,8.2,RED); text('WELCOME TO',22,9,7.6,DARK,.82)
    # JUNKTOWN : chaque lettre sur un morceau de tôle, et un enjoliveur pour le O
    plates=[(122,54,34),(70,92,118),(150,146,136),(166,132,52),(92,104,70),None,(136,76,40),(84,88,92)]; x=3.5
    for n,(ch,c) in enumerate(zip('JUNKTOWN',plates)):
        y=25+R.choice((-.8,0,.8)); a=R.uniform(-2.5,2.5); w=16.2; h=23.5
        p=Image.new('RGBA',(int((w+6)*Z),int((h+6)*Z))); q=ImageDraw.Draw(p); o=3*Z
        if c:
            q.rectangle((o,o,o+w*Z,o+h*Z),fill=tuple(int(v*.45) for v in c)); q.rectangle((o+Z*.8,o+Z*.8,o+w*Z-Z*.9,o+h*Z-Z*.9),fill=c)
            for i,j in ((2,2),(w-2,2),(2,h-2),(w-2,h-2)): q.ellipse((o+i*Z-Z*.8,o+j*Z-Z*.8,o+i*Z+Z*.8,o+j*Z+Z*.8),fill=(36,30,26))
            ink=(30,24,20) if sum(c)>330 else (228,218,190); f=ImageFont.truetype(N,int(17*Z/.70)); l,_,r,_=f.getbbox(ch); t=f.getbbox('H'); g=Image.new('L',(r-l+4,int(17*Z)+6)); ImageDraw.Draw(g).text((2-l,2-t[1]),ch,font=f,fill=255); g=g.resize((min(g.width,int((w-3.6)*Z)),g.height)); p.paste(ink,(int(o+w*Z/2-g.width/2),int(o+(h-17)/2*Z)),g)
        else:
            cx,cy=o+w*Z/2,o+h*Z/2
            for r,v in ((10.2,34),(9.4,196),(7.0,92),(6.2,168),(3.0,60),(2.2,214)): q.ellipse((cx-r*.86*Z,cy-r*Z,cx+r*.86*Z,cy+r*Z),fill=(v,v,int(v*.96)))
            for s in range(10): u=s*math.pi/5; q.line((cx+3.2*Z*math.cos(u)*.86,cy+3.2*Z*math.sin(u),cx+6*Z*math.cos(u)*.86,cy+6*Z*math.sin(u)),fill=(84,84,80),width=int(Z*.8))
        p=p.rotate(a,Image.BICUBIC); sh=Image.new('RGBA',p.size,(20,16,12,0)); sh.putalpha(p.getchannel('A').point(lambda v:v*150//255)); im.paste(sh,(int((x-3+1.1)*Z),int((y-3+1.1)*Z)),sh); im.paste(p,(int((x-3)*Z),int((y-3)*Z)),p); x+=17.1
    d=ImageDraw.Draw(im); d.rectangle((0,int(51.5*Z),W*Z,H*Z),fill=RED); text('NEW CALIFORNIA REPUBLIC',9,54.2,6.0,(226,216,186),.86,.12)
else:   # la Vitrine de Vault-Tec, sur la route : bleu et jaune, et toujours ouvert
    BLUE,YEL,WHITE=(30,58,112),(222,178,52),(226,222,206); d.rectangle((0,0,W*Z,H*Z),fill=BLUE); cx,cy=24,26
    for k in range(12): a=k*math.pi/6; d.polygon(z(*[(cx+r*math.sin(a+s),cy-r*math.cos(a+s)) for r,s in ((14,-.17),(19,-.12),(19,.12),(14,.17))]),fill=YEL)
    for r,c in ((15.5,YEL),(11,BLUE),(8.5,YEL),(4,BLUE)): d.ellipse((cx*Z-r*Z,cy*Z-r*Z,cx*Z+r*Z,cy*Z+r*Z),fill=c)
    text('VAULT-TEC',46,13,12.5,YEL,.80,-.35); text('SHOWROOM',46.5,31.5,9.6,WHITE,.80,-.05)
    d.rectangle((0,int(50*Z),W*Z,H*Z),fill=YEL); text('OPEN 9 TO 6, EVERY DAY',11,53.4,6.2,BLUE,.88,.15)
im=im.resize((W*2,H*2),Image.LANCZOS)
def noise(seed):
    r=random.Random(seed); g=[[r.random() for _ in range(64)] for _ in range(64)]
    def at(x,y,c): i,j=int(x//c),int(y//c); u,v=x/c-i,y/c-j; G=lambda a,b:g[b%64][a%64]; return (G(i,j)*(1-u)+G(i+1,j)*u)*(1-v)+(G(i,j+1)*(1-u)+G(i+1,j+1)*u)*v
    return lambda x,y:.45*at(x,y,11)+.33*at(x+31,y+17,5)+.22*at(x+5,y+43,2)
rust,dirt=noise(4),noise(9); mix=lambda c,e,k:tuple(c[i]*(1-k)+e[i]*k for i in range(3)); px=im.load(); holes=[(30,45,1.4),(34,43,1.1),(86,14,1.4)]
def paint(u,v):                                  # le temps qu'il a fait : poussière en bas, rouille aux bords, trois balles
    c=px[min(W*2-1,int(u*2)),min(H*2-1,int(v*2))]; e=min(u,W-u,v+3,(H-v)); k=max(0,(dirt(u,v)-.5)*.9)+max(0,(v-46)/H*.35); c=mix(c,(92,74,52),min(.55,.10+k))
    if rust(u,v)>.66-max(0,(5-e)*.05): c=mix(c,(104,56,28),.62)
    for hx,hy,r in holes:
        D=math.hypot(u-hx,v-hy); c=(16,12,10) if D<r else mix(c,(110,58,30),.7) if D<r+1.3 or abs(u-hx)<.8 and 0<v-hy<7 else c
    g=R.uniform(.92,1.05); return tuple(max(0,min(255,x*g*.93)) for x in c)
def ix(c,memo={}):
    c=tuple(int(v) for v in c)
    if c not in memo: memo[c]=min((i for i in range(1,229)),key=lambda i:3*(PAL[i][0]-c[0])**2+5*(PAL[i][1]-c[1])**2+2*(PAL[i][2]-c[2])**2)
    return memo[c]
# le panneau penche : le haut suit l'ombre du cadre (47 à x=20, 16 à x=143), le bas suit son rebord
w,h=169,164; data=bytearray(w*h)
for X in range(8,150):
    top,low=(47.5-.252*(X-20)) if 17<=X<=144 else (44-.25*(X-12)) if X<17 else 12-.25*(X-146),112.5-.236*(X-10)
    for Y in range(int(math.ceil(top)),int(low)+1):
        v=(Y-(47.5-.252*(X-20)))/(low-(47.5-.252*(X-20)))*H; data[Y*w+X]=ix(paint(X-8+.5,max(0,min(H-.1,v))))
open(os.path.join(OUT,NAME+'.frm'),'wb').write(struct.pack('>IHHH6h6h6II',4,10,0,1,*[0]*12,*[0]*6,12+len(data))+struct.pack('>HHIhh',w,h,len(data),0,0)+bytes(data))
if len(sys.argv)>3:
    b=open(sys.argv[3],'rb').read()[74:]; o=Image.new('RGB',(w,h),(104,84,64)); [o.putpixel((i%w,i//w),PAL[data[i] or b[i]]) for i in range(w*h) if data[i] or b[i]]; s=Image.new('RGB',(w*5+w,h*5)); s.paste(o.resize((w*5,h*5),0),(0,0)); s.paste(o,(w*5,0)); s.save(sys.argv[2])
