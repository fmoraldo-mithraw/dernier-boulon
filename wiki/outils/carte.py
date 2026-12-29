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
# --- comment chaque lieu apparait : (nom fr, nom en, page, comment fr, comment en). Les reponses citees sont controlees par wiki.py. None : le titre des lieux caches.
BASILE=('Basile : « Il y a d\'autres villages, dans le coin ? », puis « %s »','Basile: “Are there other villages around here?”, then “%s”')
DEBLOQUER=[
 ('Dernier Boulon','Last Bolt','dernier-boulon','Visible dès le début, au sud de la Fosse.','On the map from the start, south of the Den.'),
 ('Les Rivets','The Rivets','dernier-boulon','À pied, par le bas de Dernier Boulon.','On foot, through the bottom of Last Bolt.'),
 ('L\'Abri 47','Vault 47','abri-47','Par la trappe, au fond des galeries sous l\'usine de Dernier Boulon. L\'interphone l\'ouvre avec un mot de passe, un mensonge, ou un peu de Science.','Through the hatch, at the far end of the tunnels under the Last Bolt factory. The intercom opens it for a password, a lie, or a little Science.'),
 ('Bonne-Entente','Harmony','',BASILE[0]%'Parle-moi de Bonne-Entente.'+' Ou Auguste (son journal), Solène ou le frère Lambert (la moisissure), l\'Ancien Hautmont (sa patrouille).',BASILE[1]%'Tell me about Harmony.'+' Or Auguste (his log), Solène or Brother Lambert (the mold), Elder Hautmont (his patrol).'),
 ('Vis-à-Vis','Loggerheads','vis-a-vis',BASILE[0]%'C\'est comment, Vis-à-Vis ?'+' Ou Firmin, Auguste (les quatre rapports), la console de l\'abri, Sidonie.',BASILE[1]%'What\'s Loggerheads like?'+' Or Firmin, Auguste (the four reports), the Vault console, Sidonie.'),
 ('Le Zéro','The Zero','vis-a-vis','À pied, par la droite de Vis-à-Vis.','On foot, through the right side of Loggerheads.'),
 ('Providence','Providence','providence',BASILE[0]%'Et Providence ?'+' Ou Firmin, Auguste, la console de l\'abri.',BASILE[1]%'And Providence?'+' Or Firmin, Auguste, the Vault console.'),
 ('Les Pas-Encore','The Not-Yets','providence','À pied, par le haut de Providence.','On foot, through the top of Providence.'),
 ('Neuf-Cents','Nine Hundred','neuf-cents','Accepte de porter la pétition de Basile, ou demande-lui « Où est-ce qu\'elles vivent, les goules de Neuf-Cents ? » Ou Firmin, Sidonie, le coffre de Bonne-Entente.','Agree to carry Basile\'s petition, or ask him “Where do the ghouls of Nine Hundred live?” Or Firmin, Sidonie, the chest in Harmony.'),
 ('Church-City','Church-City','church-city',BASILE[0]%'Qu\'est-ce qu\'ils prient, à Church-City ?'+' Ou Rosalie, aux Rivets : « Il y a d\'autres puits dans la région ? »',BASILE[1]%'What do they pray to, in Church-City?'+' Or Rosalie, in the Rivets: “Are there any other wells around here?”'),
 ('Le Tribut et le bunker','Tribute and the bunker','bunker',BASILE[0]%'Et ce bunker secret, il est où ?'+' Ou la patrouille en armure, au nord de Dernier Boulon, ou le frère Anselin.',BASILE[1]%'And this secret bunker, where is it?'+' Or the armored patrol, north of Last Bolt, or Brother Anselin.'),
 ('Le Péage','The Tollhouse','peage','Firmin, la console de l\'abri, Hortense ou Achille (contre l\'autre côté de la route), Hautmont (il cherche une recrue), Onésime (il lui faut une brahmine), ou Lola, aux Rivets, pour 40 $.','Firmin, the Vault console, Hortense or Achille (against the other side of the road), Hautmont (he wants a recruit), Onésime (he needs a brahmin), or Lola, in the Rivets, for $40.'),
 ('Le Relais','The Relay','relais','Onésime, au Tribut : « Et la Confrérie, elle n\'a pas de quoi se nourrir toute seule ? » Ou Théobald, à propos de son fils, ou Durance.','Onésime, in Tribute: “And the Brotherhood, can\'t it feed itself?” Or Théobald, about his son, or Durance.'),
 None,
 ('La station Sans-Plomb, la Casse, la Ferme morte','The Unleaded station, the Scrapyard, the Dead Farm','bunker','Gontran, devant la porte du bunker : « Qu\'est-ce qu\'ils vous ont pris, ces pillards ? » Les trois apparaissent ensemble.','Gontran, at the bunker door: “What did those raiders take from you?” All three appear together.'),
 ('Le poste avancé de la Confrérie','The Brotherhood\'s forward post','relais','Carmin, au Relais, quand il demande une preuve.','Carmin, at the Relay, when he asks for proof.'),
 ('La Kermesse','The Funfair','kermesse','Réunis les quatre morceaux de son affiche : la carte est au dos.','Put together the four pieces of its poster: the map is on the back.')]
# --- la deuxieme partie
DEBLOQUER2=[
 ('Dépôtville','Junktown','depotville','Le sénateur Howard Tibbets, à la capitale de la RNC, dans le bureau de la présidente Tandi : « Je cherche du travail. »','Senator Howard Tibbets, in the capital of the NCR, in President Tandi\'s office: “I\'m looking for work.”'),
 ('Le camp khan','The Khan camp','depotville','Le commandant Maddox, à Dépôtville, quand tu acceptes sa mission.','Commander Maddox, in Junktown, when you take her mission.'),
 ('La Station de pompage','The pumping Station','depotville','Briggs, à la porte, ou Maddox, au retour du camp. Le chariot t\'y emmène.','Briggs, at the gate, or Maddox, when you come back from the camp. The wagon takes you there.'),
 ('La carrière, la Source et le Gué','The quarry, the Spring and the Ford','eau-claire','Samuel Ott : « De l\'eau claire. Elle sort de la roche, sous votre réservoir. » Les trois apparaissent ensemble.','Samuel Ott: “Clear water. It comes out of the rock, under your tank.” All three appear together.'),
 ('Le ravin','The ravine','eau-claire','Samuel Ott trace la ligne avec deux points, ou avec la carte de Temur.','Samuel Ott draws the line with two points, or with Temur\'s map.'),
 ('Le camp des os','The camp of bones','khans','Maddox ou la maire, une fois l\'eau revenue et les trois casques trouvés.','Maddox or the mayor, once the water is back and the three helmets have been found.'),
 ('Trois-Citernes','Three Cisterns','khans','La peau peinte, au camp des os.','The painted hide, at the camp of bones.'),
 ('Le Dino Motel','The Dino Motel','khans','La clé sous l\'assiette de Checheg, à Trois-Citernes.','The key under Checheg\'s plate, in Three Cisterns.'),
 ('Saltfork','Saltfork','veilleur','Samuel Ott, quand tu as lu les huit douilles de Caleb.','Samuel Ott, once you have read Caleb\'s eight shell cases.'),
 ('Les deux mines','The two mines','veilleur','La lettre, au fond du puits couvert de Saltfork.','The letter, at the bottom of the covered well in Saltfork.'),
 ('La gorge','The gorge','veilleur','Le cahier de Josiah, dans la mine.','Josiah\'s notebook, in the mine.')]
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
