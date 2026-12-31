"""Les images du wiki : chaque personne et chaque objet a cliquer, entoure, tel que la carte le montre.
python3 wiki/outils/images.py [nom...]   (apres ./build.sh ; il faut SHELTER_DIR comme pour build.sh)"""
import os,subprocess,sys,tempfile,concurrent.futures as cf
from PIL import Image,ImageDraw
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); W=os.environ.get('TOWN',R+'/bin/Debug/net8.0/town'); OUT=R+'/wiki/images'; os.makedirs(OUT,exist_ok=True)
CARTES='BOULON2 ABRI47 BONENT VISAVIS PROVID PEAGE RIVETS ZERO PASENC BUNKER NEUFCENT RELAIS AVANT EGLISE STATION FOND1 FOND2 LABO47 KERMES2 METEO9 DEUXPUI FOSSEPA CARRIE3 DEPOT1 DEPOT2 DEPOT3'.split()
# objets : nom, carte, niveau, x, y, hauteur a entourer (en pixels du jeu)
OBJETS={'BONELLH':('CARRIE3',0,88,133,26),'BOREGCA':('CARRIE3',0,104,115,14),'BOTERRI':('DEPOT1',0,73,114,14),'BOANTEN':('METEO9',0,116,82,24),'trappe_interphone':('BOULON2',2,127,67,40),'generatrice':('BOULON2',0,128,80,40),'caisse_piece':('BOULON2',1,119,96,36),'caisse_nino':('BOULON2',0,114,119,14),'presse':('BOULON2',0,116,92,34),'puits_boulon':('BOULON2',0,80,94,20),
 'console':('ABRI47',2,142,110,46),'ascenseur':('ABRI47',0,95,69,40),'terminal_porte':('ABRI47',0,99,101,30),'armoire_vasseur':('ABRI47',2,102,104,34),
 'coffre_disque':('BONENT',0,127,87,12),'puits_bonne_entente':('BONENT',0,110,117,20),'souche':('STATION',1,103,118,10),'futs':('STATION',0,96,84,16),'sous_station':('STATION',0,117,77,24),'echelle_station':('STATION',0,118,105,30),
 'manne':('PROVID',0,103,88,34),'poteau':('PEAGE',0,79,109,34),'brouette':('RIVETS',0,92,52,14),'pompe_rivets':('RIVETS',0,111,128,24),'pompe_tribut':('BUNKER',0,102,120,20),'porte_bunker':('BUNKER',0,99,95,36),'relique':('BUNKER',2,87,84,24),
 'registre4':('FOND1',0,74,124,30),'cabine4':('FOND1',0,97,115,40),'pupitre':('FOND1',1,141,80,30),'terminal_pause':('LABO47',0,132,76,24),'cabine6':('LABO47',0,77,101,40),'valves':('FOND2',1,127,133,24),
 'coffre_poste1':('POSTE1',0,101,86,12),'coffre_poste2':('POSTE2',0,104,97,12),'coffre_poste3':('POSTE3',0,103,89,12),'tonneau':('KERMES2',0,76,121,16),'pompes':('FOND2',1,128,118,44)}
GRANDS={'BOMACHI':30,'BOSILEN':34,'BOSERVI':34,'BOTROMP':24,'BODESTI':34,'BOCHEFD':26}
def shot(nom,carte,niv,x,y,haut):
    z=1.5; w,h=460,330; f=tempfile.mktemp(suffix='.png'); subprocess.run([W,'shot',carte+'.MAP',str(niv),f,str(w),str(h),str(x),str(y),str(z)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    if not os.path.exists(f): return nom+' : pas d image'
    im=Image.open(f).convert('RGB'); os.remove(f); d=ImageDraw.Draw(im); cx,cy=w/2,h/2-haut*z*.72; rx,ry=(20+haut*.35)*z,(haut*.8+14)*z
    for k,c in ((3,(20,20,20)),(0,(255,214,40))):
        for t in range(3): d.ellipse((cx-rx-t-k*.6,cy-ry-t-k*.6,cx+rx+t+k*.6,cy+ry+t+k*.6),outline=c)
    ty=cy-ry-8; d.polygon([(cx-9,ty-20),(cx+9,ty-20),(cx,ty-3)],fill=(255,214,40),outline=(20,20,20)); im.save(OUT+'/'+nom+'.jpg',quality=82,optimize=True); return None
# Ceux qu'un script pose quand l'histoire le demande ne sont pas sur les cartes : ils viennent des captures des parties d'essai (nom : capture, x, y, hauteur).
# Ceux qu'un script fait venir : la vue de l'endroit, et leur dessin debout colle dessus (carte, niveau, x, y, dessin, sens).
POSES={'BOERDEM':('CAMPKH2',0,106,96,'hmboxb',3),'BOGILMO':('DEPOT2',0,86,113,'hmlthr',3),'BOHOLMP':('DEPOT1',0,98,81,'nmmexi',3),'BOEZRAP':('DEPOT3',0,116,127,'nmpeas',3),'BOSHERI':('DEPOT2',0,72,138,'nmcopp',2),'BOPRISO':('DEPOT2',0,70,127,'nmlosr',2),'BOADLER':('DEPOT3',0,139,96,'nmoldd',3),'BOCRANE':('CARRIE3',0,102,124,'nmbsnp',4),'BOACHET':('BOULON2',0,98,102,'nmfatt',2),'BORELEV':('BONENT',0,107,113,'nmprmb',2),'BOBASSE':('PROVID',0,87,138,'nmoldd',2),'BOFAUXL':('EGLISE',0,86,125,'nmfatt',3),'BOGUERI':('RIVETS',0,91,121,'nmlabb',3),'BOCYPRI':('VISAVIS',0,67,109,'hmlthr',3),'BOINSPE':('PEAGE',0,68,112,'hmlthr',2),'BOVOLEU':('NEUFCENT',0,81,104,'hmmetl',2),'BOUNITE':('FOND1',1,109,84,'marobo',2)}
def pose(nom,carte,niv,x,y,art,sens):
    import struct
    d=tempfile.mkdtemp(); src=R+'/work/game/mods/dernier_boulon/art/critters/'+art+'aa.frm'
    if not os.path.exists(src): subprocess.run([W,'cat',d,'art/critters/'+art+'aa.frm'],stdout=subprocess.DEVNULL); src=d+'/'+art+'aa.frm'
    b=open(src,'rb').read(); o=struct.unpack('>6I',b[34:58])[sens]+62; w,h=struct.unpack('>HH',b[o:o+4]); px=b[o+12:o+12+w*h]
    i=Image.frombytes('P',(w,h),px); i.putpalette([min(255,v*4) for v in open(R+'/work/combinaison/color.pal','rb').read()[:768]]); m=Image.frombytes('L',(w,h),bytes(255 if v else 0 for v in px)); z=1.5
    e=shot(nom,carte,niv,x,y,26)
    if e: return e
    f=OUT+'/'+nom+'.jpg'; im=Image.open(f).convert('RGB'); i=i.convert('RGB').resize((int(w*z),int(h*z)),0); im.paste(i,(230-i.width//2,165+6-i.height),m.resize(i.size,0)); im.save(f,quality=85,optimize=True); return None
CAPTURES={'BOLIEUM':('porte48/p48_moreno',642,275,26,1.3),'terminal_tourelles':('tourelles/to_entree',562,276,38),'BOIMPAT':('obst_a/a0',848,250,26),'BOCOMIT':('obst_b/cx',1040,252,26),'sacoche':('obst_b/d1',600,329,8),'coffre_seraphin':('obst_b/e0',662,338,14),'BOSUZON':('kermesse/k2',529,310,26),'BOPIPOO':('kermesse/k6',688,238,26),'BOTABLO':('kermesse/k10',752,382,26),'BOTROMP':('kermesse/k14',911,214,26),'trappe_bonne_entente':('station/trappe',560,292,6)}
def capture(nom,f,x,y,haut,gros=1):   # gros : de plus pres, quand la fenetre de dialogue est autour
    f=R+'/test/vues/'+f+'.jpg'
    if not os.path.exists(f): return nom+' : pas de capture (jouer la partie '+f.split('/')[-2]+')'
    im=Image.open(f).convert('RGB').crop((x-int(153/gros),y-int(110/gros),x+int(153/gros),y+int(110/gros))).resize((460,330)); z=1.5*gros; d=ImageDraw.Draw(im); cy=165-haut*z*.72; rx,ry=(20+haut*.35)*z,(haut*.8+14)*z
    for k,c in ((3,(20,20,20)),(0,(255,214,40))):
        for t in range(3): d.ellipse((230-rx-t-k*.6,cy-ry-t-k*.6,230+rx+t+k*.6,cy+ry+t+k*.6),outline=c)
    ty=cy-ry-8; d.polygon([(221,ty-20),(239,ty-20),(230,ty-3)],fill=(255,214,40),outline=(20,20,20)); im.save(OUT+'/'+nom+'.jpg',quality=85,optimize=True)
gens={}
for c in CARTES:
    for l in subprocess.run([W,'releve',c],capture_output=True,text=True).stdout.splitlines():
        p=l.split('|')
        if len(p)>8 and p[2]=='1' and p[8].startswith('BO') and p[8] not in gens: gens[p[8]]=(c,int(p[1]),int(p[4]),int(p[5]),GRANDS.get(p[8],26))
if __name__=='__main__':
    vus=set(sys.argv[1:]); todo=[(n,)+v for n,v in list(OBJETS.items())+list(gens.items()) if v[2] and n not in CAPTURES and (not vus or n in vus)]
    with cf.ThreadPoolExecutor(8) as ex: pb=[r for r in ex.map(lambda t:shot(*t),todo) if r]
    pb+=[r for r in (capture(n,*v) for n,v in CAPTURES.items() if not vus or n in vus) if r]
    pb+=[r for r in (pose(n,*v) for n,v in POSES.items() if not vus or n in vus) if r]
    print(len(todo),'images ;',pb)
