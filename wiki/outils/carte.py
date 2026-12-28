# -*- coding: utf-8 -*-
"""La carte du monde du wiki, avec les villes du mod par rapport a la Fosse. Les positions viennent de src/Make.cs (tableau `at`), le fond du jeu :
town get art/intrface/wrldmp00.frm ... wrldmp19.frm (une seule fois), puis python3 wiki/outils/carte.py, puis wiki.py.
La Kermesse, le poste avance et les trois postes de pillards n'y sont pas : le joueur doit les trouver."""
import math,os,re,struct
I=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(I); R=os.path.dirname(W)
CADRE=(140,80,790,840); FOSSE=(473+25,272+25)
# nom, page du wiki, rang dans `at`, cote de l'etiquette
VILLES=[(('Dernier Boulon et l\'Abri 47','Last Bolt and Vault 47'),'dernier-boulon',0,'d'),(('Bonne-Entente','Harmony'),'',2,'d'),(('Neuf-Cents','Nine Hundred'),'neuf-cents',7,'g'),(('Le Péage','The Tollhouse'),'peage',5,'h'),(('Vis-à-Vis et le Zéro','Loggerheads and the Zero'),'vis-a-vis',3,'h'),(('Providence et les Pas-Encore','Providence and the Not-Yets'),'providence',4,'b'),(('Church-City','Church-City'),'church-city',10,'d'),(('Le Tribut et le bunker','Tribute and the bunker'),'bunker',6,'d'),(('Le Relais','The Relay'),'relais',8,'g')]
JEU=[(('La Fosse','The Den'),473+25,272+25,'d'),(('Klamath','Klamath'),373+25,122+25,'d'),(('Arroyo','Arroyo'),173+12,122+12,'d'),(('Redding','Redding'),673+25,522+25,'h')]
def positions():
    s=open(R+'/src/Make.cs',encoding='utf-8').read(); return [tuple(map(int,q)) for q in re.findall(r'\{(\d+),(\d+)\}',re.search(r'int\[,\] at=\{(.*?)\};',s).group(1))]
def ou(x,y,lg=0):
    """Direction et distance depuis la Fosse, en cases de la carte du monde (50 pixels)."""
    dx,dy=x-FOSSE[0],y-FOSSE[1]; a=math.degrees(math.atan2(dx,dy))%360; n=max(1,round(max(abs(dx),abs(dy))/50))
    return (('south','southeast','east','northeast','north','northwest','west','southwest') if lg else ('au sud','au sud-est','à l\'est','au nord-est','au nord','au nord-ouest','à l\'ouest','au sud-ouest'))[int((a+22.5)//45)%8],n
def points(lg=0):
    at=positions(); L=[]
    for nom,cle,k,cote in VILLES:
        r=25 if k in(0,3,4,7) else 12; x,y=at[k][0]+r,at[k][1]+r; d,n=ou(x,y,lg); L.append(dict(nom=nom[lg],liste=nom[lg],cle=cle,x=x,y=y,cote=cote,ou='%d %s%s %s'%(n,('case','square')[lg],'s' if n>1 else '',d)))
    L[0]['liste']=('Dernier Boulon et les Rivets','Last Bolt and the Rivets')[lg]; v=('L\'Abri 47','Vault 47')[lg]; L.insert(1,dict(nom=v,liste=v,cle='abri-47',x=0,y=0,cote='',ou=('sous Dernier Boulon','under Last Bolt')[lg])); return L
def fond():
    from PIL import Image
    p=open(R+'/work/get/color.pal','rb').read()[:768]; pal=[min(255,v*4) for v in p]; im=Image.new('RGB',(1400,1500))
    for i in range(20):
        d=open(R+'/work/get/art_intrface_wrldmp%02d.frm'%i,'rb').read(); w,h=struct.unpack('>HH',d[62:66]); t=Image.frombytes('P',(w,h),d[74:74+w*h]); t.putpalette(pal); im.paste(t.convert('RGB'),((i%4)*350,(i//4)*300))
    return im.crop(CADRE)
TEXTE=('Une case de la carte du monde fait un carreau du quadrillage. Dernier Boulon se voit dès le début ; les autres lieux apparaissent quand quelqu\'un t\'en parle. Quelques endroits ne sont pas sur cette carte : à toi de les trouver.','A square on the world map is one square of the grid. Last Bolt shows from the start; the other places appear when somebody tells you about them. A few spots are not on this map: they are yours to find.')
if __name__=='__main__':
  from PIL import Image,ImageDraw,ImageFont
  f=fond()
  for lg in (0,1):
    S=2; im=f.resize((f.width*S,f.height*S),3); d=ImageDraw.Draw(im); X,Y=CADRE[:2]
    T=lambda z:ImageFont.truetype(next(p for p in('/mnt/c/Windows/Fonts/arialbd.ttf','C:/Windows/Fonts/arialbd.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(p)),z)
    def mettre(nom,x,y,cote,mod):
        x,y=(x-X)*S,(y-Y)*S; r=10*S if mod else 7*S; d.ellipse((x-r-S*2,y-r-S*2,x+r+S*2,y+r+S*2),fill=(20,58,120) if mod else (28,36,48)); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,209,59) if mod else (255,255,255))
        t=T(17*S); w=d.textlength(nom,font=t); h=19*S; px,py=6*S,3*S; bx={'d':x+r+6*S,'g':x-r-6*S-w-2*px,'h':x-w/2-px,'b':x-w/2-px}[cote]; by={'d':y-h/2-py,'g':y-h/2-py,'h':y-r-5*S-h-2*py,'b':y+r+5*S}[cote]
        d.rounded_rectangle((bx,by,bx+w+2*px,by+h+2*py),4*S,fill=(29,79,159) if mod else (243,239,225)); d.text((bx+px,by+py-S),nom,font=t,fill=(255,255,255) if mod else (28,36,48))
    for p in JEU: mettre(p[0][lg],p[1],p[2],p[3],False)
    for p in points(lg):
        if p['x']: mettre(p['nom'],p['x'],p['y'],p['cote'],True)
    im.resize((975,1140),3).save(W+'/images/carte'+('','_en')[lg]+'.jpg',quality=86,optimize=True); print('\n'.join(p['nom']+' : '+p['ou'] for p in points(lg)))
