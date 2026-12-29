#!/usr/bin/env python3
"""La galerie en taille reelle : galerie.py BRUT SORTIE. BRUT contient NOM_NIVEAU.png et .txt (photos geantes du moteur, commande `photo` du banc) ;
SORTIE recoit une image recadree et une vignette par niveau, et index.html (galerie_modele.html), a ouvrir dans un navigateur : molette, glisser, noms des gens."""
import sys,os,json
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
G=[("La vallée",[("BOULON2",0,"Dernier Boulon"),("BOULON2",1,"La cave de l'usine"),("BOULON2",2,"Les galeries"),("RIVETS",0,"Les Rivets"),("BONENT",0,"Bonne-Entente"),("STATION",0,"La station 61, dortoir"),("STATION",1,"La station 61, galerie"),("VISAVIS",0,"Vis-à-Vis"),("ZERO",0,"Le Zéro"),("PROVID",0,"Providence"),("PASENC",0,"Les Pas-Encore"),("NEUFCENT",0,"Neuf-Cents"),("EGLISE",0,"Church-City")]),
 ("Les pillards",[("PEAGE",0,"Le Péage"),("RELAIS",0,"Le Relais"),("KERMES2",0,"La Kermesse"),("POSTE1",0,"Les Sans-Plomb"),("POSTE2",0,"La Casse"),("POSTE3",0,"Les faux fermiers")]),
 ("La Confrérie",[("BUNKER",0,"Le Tribut"),("BUNKER",1,"Le bunker, niveau 1"),("BUNKER",2,"Le bunker, niveau 2"),("AVANT",0,"Le poste avancé")]),
 ("L'Abri 47",[("ABRI47",0,"Abri 47, niveau 1"),("ABRI47",1,"Abri 47, niveau 2"),("ABRI47",2,"Abri 47, niveau 3"),("FOND1",0,"Niveau 4, les quartiers"),("FOND1",1,"Niveau 5, sécurité et archives"),("LABO47",0,"Niveau 6, les laboratoires"),("FOND2",0,"Niveau 7, les répétitions"),("FOND2",1,"Niveau 8, la salle de lecture")]),
 ("La Soif",[("DEPOT1",0,"Dépôtville, l'entrée"),("DEPOT2",0,"Dépôtville, le centre"),("DEPOT3",0,"Dépôtville, le quartier du Crash House"),("CAMPKH",0,"Le camp khan"),("POMPE",0,"La Station de pompage"),("COLLEC",0,"Le collecteur, niveau 1"),("COLLEC",1,"Le collecteur, niveau 2"),("COLLEC",2,"Le collecteur, niveau 3"),("CARRIE",0,"La carrière"),("CARRIE",1,"La carrière, sous terre"),("SOURCE",0,"La source"),("GROTTE",0,"La grotte, niveau 1"),("GROTTE",1,"La grotte, niveau 2"),("GUE",0,"Le Gué"),("DEHORS",0,"Le ravin de l'Abri 48"),("ABRI48",0,"Abri 48, niveau 1"),("ABRI48",1,"Abri 48, niveau 2"),("ABRI48",2,"Abri 48, niveau 3"),("NIVO48",0,"Abri 48, niveau 4")]),
 ("La chasse aux Khans",[("CAMPOS",0,"Le camp des os"),("HAMEAU",0,"Trois-Citernes"),("MOTEL",0,"Le motel au dinosaure"),("REPAIRE",0,"Le repaire, niveau 1"),("REPAIRE",1,"Le repaire, niveau 2"),("REPAIRE",2,"Le repaire, niveau 3")]),
 ("Le Veilleur",[("SALTFRK",0,"Saltfork"),("FRERES",0,"Les deux mines, surface"),("FRERES",1,"Les deux mines, première galerie"),("FRERES",2,"Les deux mines, seconde galerie"),("GORGE",0,"La gorge"),("GORGE",1,"La gorge, la grotte"),("GORGE",2,"La gorge, la crête")]),
 ("Le Docteur",[("COLONNE",0,"Les Colonnes"),("BALANCO",0,"La Balançoire"),("METEO9",0,"La station météo 9"),("DEUXPUI",0,"Deux-Puits"),("ARRETBU",0,"L'arrêt de bus"),("FOSSEPA",0,"La Fosse aux Paris"),("NULPART",0,"Entre deux endroits")])]
def sol(im):
    """Le rectangle ou il y a vraiment du sol : une colonne ou une ligne compte si un vingtieme au moins de la vue y est peint (un buisson pose hors de la carte n'en fait pas partie)."""
    import numpy as np
    m=np.asarray(im.convert('L'))>18; tout=np.argwhere(m.any(1)); 
    if not len(tout): return 0,0,im.width,im.height
    c=np.flatnonzero(m.sum(0)>m.sum(0).max()*.12); l=np.flatnonzero(m.sum(1)>m.sum(1).max()*.05); return int(c[0]),int(l[0]),int(c[-1])+1,int(l[-1])+1
def une(a):
    brut,out,n,e=a; f=f'{brut}/{n}_{e}'
    if not os.path.exists(f+'.png'): return n,e,None
    im=Image.open(f+'.png').convert('RGB'); P=[l.split(' ',6) for l in open(f+'.txt',encoding='utf-8').read().splitlines() if l[:1].isdigit()]
    # cadre : ce qui est pose (ni bloc invisible 344 et suivants, ni grille), pas le sable vide autour
    Q=[(int(p[2]),int(p[3])) for p in P if not(p[0]=='2' and int(p[1]) in(67,344,620,621,622))] or [(4000,1850)]
    X=sorted(x for x,_ in Q); Y=sorted(y for _,y in Q); bb=sol(im)   # sans le sol noir du bord
    box=(max(bb[0],X[0]-170),max(bb[1],Y[0]-190),min(bb[2],X[-1]+170),min(bb[3],Y[-1]+110)); im=im.crop(box); w,h=im.size
    if len(im.getcolors(1<<24) or [])<=256: im.quantize(256,dither=0).save(f'{out}/img/{n}_{e}.png',optimize=False)
    else: im.save(f'{out}/img/{n}_{e}.png',compress_level=6)
    v=im.copy(); v.thumbnail((640,400),Image.LANCZOS); v.save(f'{out}/img/{n}_{e}_v.jpg',quality=85)
    gens=[[int(p[2])-box[0],int(p[3])-box[1],p[6]] for p in P if p[0]=='1' and p[4]=='0' and p[6] not in('-','')]
    return n,e,dict(f=f'{n}_{e}',w=w,h=h,g=gens)
if __name__=='__main__':
    from multiprocessing import Pool
    brut,out=sys.argv[1:3]; os.makedirs(out+'/img',exist_ok=True); D=[]
    with Pool(4) as p: R={(n,e):d for n,e,d in p.map(une,[(brut,out,n,e) for _,l in G for n,e,_ in l],chunksize=1)}
    for g,l in G: D.append(dict(nom=g,vues=[dict(R[n,e],nom=t) for n,e,t in l if R[n,e]])); [print('!!! manque',n,e) for n,e,_ in l if not R[n,e]]
    t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'galerie_modele.html'),encoding='utf-8').read(); open(out+'/index.html','w',encoding='utf-8').write(t.replace('/*DONNEES*/[]',json.dumps(D,ensure_ascii=False).replace('</','<\\/'))); print('vues',sum(len(g['vues']) for g in D),'gens',sum(len(v['g']) for g in D for v in g['vues']))
