#!/usr/bin/env python3
"""Les images de la deuxieme partie du wiki, prises dans les photos geantes du moteur (tools/galerie.py) : les gens qu'un script pose y sont, avec leur vraie place.
python3 wiki/outils/photos.py BRUT RELEVE   (BRUT : les NOM_NIVEAU.png et .txt ; RELEVE : la sortie de `town releve CARTE`, qui donne la case de ce qui porte un script)"""
import os,re,sys
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT=R+'/wiki/images/'
# image : (carte, niveau, nom affiche dans le jeu, hauteur a entourer[, prototype])
L=dict(BOMADDO=('DEPOT2',0,'Ruth Maddox',26),BOHELEN=('DEPOT2',0,'Hélène Darkwater',26),BOOTTSA=('DEPOT2',0,'Samuel Ott',26),BOBRIGG=('DEPOT1',0,'Walt Briggs',26),BOCALEB=('DEPOT3',0,'Caleb Stroud',26),
 BOTOLUI=('CAMPKH',0,'Tolui',26),BOVERSK=('POMPE',0,'Khan au fût|Khan masqué|Le Khan.*',26),BOKELLE=('POMPE',0,'Simon Keller',26),
 BOCORIV=('COLLEC',0,'Ivo',14),BOPUPIC=('COLLEC',1,'Pupitre.*',24),BOVANNP=('COLLEC',0,'Vanne bleue',16),BOVANNF=('COLLEC',0,'Vanne jaune',16),BOVANNR=('COLLEC',0,'Vanne rouge',16),BOTESSA=('COLLEC',1,'Tessa',26),BOORHAN=('COLLEC',2,'Orhan',26),BOFUTSV=('COLLEC',2,'Fûts',24),BOFILCL=('COLLEC',2,"Filet.*|Eau claire",16),BOCOFSA=('COLLEC',2,'Coffre',14),
 BOCRANE=('CARRIE3',0,'Silas Crane',26),BONELLH=('CARRIE3',0,'Nell Hobbs',26),BOREGCA=('CARRIE3',0,'Registre.*',14),BOMURHU=('CARRIE3',1,'Mur.*',24),BOSARNA=('SOURCE',0,'Sarnaï',26),BOTEMUR=('GROTTE',0,'Temur',26),BOCOFTE=('GROTTE',0,'Coffre.*',14),BOEAUGR=('GROTTE',0,'Rivière.*|Eau.*',20),BOHASKJ=('GUE',0,'Jonas Hask',26),
 BOGRILL=('DEHORS',0,'Grille.*',18),BOJOCHI=('DEHORS',0,'Jochi',26),BOOAKES=('ABRI48',0,'Nathan Oakes',26),BOMICRO=('ABRI48',0,'Micro.*',20),BOLETTR=('ABRI48',0,'.*[Ll]ettres',24),BOADAVT=('ABRI48',1,'Ada Novak',26),BOMAINT=('ABRI48',1,'.*[Mm]aintenance.*',34),BOVANCE=('NIVO48',0,'Vance',26),BOSASMO=('NIVO48',0,'Sas.*|Valise.*',16),
 BOBAYAN=('CAMPOS',0,'Bayan',26),BOPISTE=('CAMPOS',0,'Peau peinte',14),BOGRANG=('HAMEAU',0,'Porte.*',34),BOCHECH=('HAMEAU',0,'Checheg',26),BOCLESE=('HAMEAU',0,'Table',20),BODORJG=('MOTEL',0,'Dorj',26),trou_motel=('MOTEL',0,'.*',16,584),
 BOGUETK=('REPAIRE',0,'Odval',26),fil_repaire=('REPAIRE',0,'Fil.*',12,1019),BOBATAR=('REPAIRE',1,'Bataar',26),BONARAN=('REPAIRE',1,'Narantsetseg',26),BOKUCHL=('REPAIRE',1,'Kuchlug',26),BOTOGOR=('REPAIRE',2,'Togoril',26),
 BOPUITC=('SALTFRK',0,'.*planches|Puits couvert.*|Puits.*',24),BOTELEA=('FRERES',1,'Téléphone.*',28),BOLAMPS=('FRERES',1,'.*[Ll]ampes.*',30),BOCACHE=('FRERES',2,'Table.*',20),BOCORSO=('FRERES',0,'Corso',26),BOELIMA=('GORGE',0,'Eli Marsh',26),BONORAB=('GORGE',1,'Nora Bell',26),BONOURR=('GORGE',0,'Caisses.*|Vivres.*',18),BOCARNE=('GORGE',2,'Carnet.*',12),BOMECHE=('GORGE',0,'Mèche',12))
HAUT=dict(BOVANNP=(-10,54),BOVANNF=(-10,54),BOVANNR=(-10,54),BOLETTR=(0,26),BOMURHU=(-32,22))   # ce qui est accroche plus haut que sa case
def rond(c,haut,nom):
    im=c.resize((460,330),Image.LANCZOS); z=1.5; d=ImageDraw.Draw(im); cy=165-haut*z*.72; rx,ry=(20+haut*.35)*z,(haut*.8+14)*z
    for k,q in ((3,(20,20,20)),(0,(255,214,40))):
        for t in range(3): d.ellipse((230-rx-t-k*.6,cy-ry-t-k*.6,230+rx+t+k*.6,cy+ry+t+k*.6),outline=q)
    ty=cy-ry-8; d.polygon([(221,ty-20),(239,ty-20),(230,ty-3)],fill=(255,214,40),outline=(20,20,20)); im.save(OUT+nom+'.jpg',quality=85,optimize=True)
if __name__=='__main__':
    B=sys.argv[1]; ouvert={}; CASES={}; DX=DY=0; CENTRE=1850; GENS={k for k,v in L.items() if v[3]==26}
    for l in open(sys.argv[2],encoding='utf-8',errors='replace'):
        c=l.split('|'); s={'BOFILPI':'fil_repaire'}.get(c[8],c[8]); s='trou_motel' if c[0]=='MOTEL' and c[3]=='584' else s; CASES.setdefault(s,[]).append((c[0],int(c[1]),int(c[4]),int(c[5])))
    # etalonnage : Tessa, posee par la carte, est aussi dans la liste de la photo
    p=next(l.split(' ',6) for l in open(B+'/COLLEC_1.txt',encoding='utf-8') if 'Tessa' in l); _,_,cx,cy=CASES['BOTESSA'][0]; DX=int(p[2])-(4000+24*(cx-99)+16*(cy-100)); DY=int(p[3])-(CENTRE-6*(cx-99)+12*(cy-100)); print('etalonnage',DX,DY)
    for nom,v in L.items():
        carte,niv,motif,haut=v[:4]; pid=v[4] if len(v)>4 else None; f=f'{B}/{carte}_{niv}'
        if not os.path.exists(f+'.png'): print('!!!',nom,': pas de photo',carte,niv); continue
        P=[l.split(' ',6) for l in open(f+'.txt',encoding='utf-8').read().splitlines() if l[:1].isdigit()]; m=[p for p in P if len(p)>6 and re.fullmatch(motif,p[6].strip()) and (pid is None or int(p[1])==pid) and (p[6]!='-' or pid)]
        if nom in CASES and (nom not in GENS or not m):   # un decor a script : sa case, puis sa place sur la photo (24 et -6 pixels le long de x, 16 et 12 le long de y)
            q=[c for c in CASES[nom] if c[0]==carte] or CASES[nom]; carte2,niv2,cx,cy=q[0]
            if carte2==carte and niv2!=niv: f=f'{B}/{carte}_{niv2}'
            m=[('2','0',4000+24*(cx-99)+16*(cy-100)+DX,CENTRE-6*(cx-99)+12*(cy-100)+DY,'0','1',nom)]
        if not m: print('!!!',nom,': pas trouve',motif,'dans',carte,niv,'|',', '.join(sorted({p[6].strip() for p in P if p[6].strip() not in('-','')}))[:420]); continue
        if f not in ouvert: ouvert={f:Image.open(f+'.png').convert('RGB')}
        q=HAUT.get(nom,(0,0)); x,y=int(m[0][2])+q[0],int(m[0][3])-q[1]; rond(ouvert[f].crop((x-153,y-110,x+153,y+110)),haut,nom)
    print('images :',sum(os.path.exists(OUT+n+'.jpg') for n in L),'/',len(L))
