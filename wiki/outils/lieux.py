#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Une vue de chaque lieu, toits compris, pour le reconnaitre en arrivant. Apres ./build.sh : python3 wiki/outils/lieux.py [CARTE...]   (SHELTER_DIR comme pour build.sh)
Les postes de pillards et le poste avance n'y sont pas, expres ; ce que le wiki tait non plus."""
import os,subprocess,sys,tempfile,concurrent.futures as cf
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); W=os.environ.get('TOWN',R+'/bin/Debug/net8.0/town'); OUT=R+'/wiki/images/'
# page -> (carte, niveau, centre x, y (None : la ou sont les gens), zoom, nom francais, nom anglais)
LIEUX={
 'dernier-boulon':[('BOULON2',0,None,None,.5,'Dernier Boulon','Last Bolt'),('RIVETS',0,None,None,.5,'Les Rivets','The Rivets'),('BONENT',0,None,None,.5,'Bonne-Entente','Harmony')],
 'abri-47':[('ABRI47',0,None,None,.5,'L\'abri, niveau 1','The Vault, level 1'),('ABRI47',1,None,None,.5,'L\'abri, niveau 2','The Vault, level 2'),('ABRI47',2,104,102,.4,'L\'abri, niveau 3','The Vault, level 3')],
 'vis-a-vis':[('VISAVIS',0,None,None,.5,'Vis-à-Vis','Loggerheads'),('ZERO',0,None,None,.5,'Le Zéro','The Zero')],
 'providence':[('PROVID',0,None,None,.5,'Providence','Providence'),('PASENC',0,100,105,.5,'Les Pas-Encore','The Not-Yets')],
 'peage':[('PEAGE',0,None,None,.5,'Le Péage','The Tollhouse')],
 'bunker':[('BUNKER',0,95,112,.5,'Le Tribut, et l\'entrée du bunker','Tribute, and the way into the bunker'),('BUNKER',1,103,93,.45,'Le bunker, premier sous-sol','The bunker, first level down'),('BUNKER',2,105,92,.45,'Le bunker, deuxième sous-sol','The bunker, second level down')],
 'relais':[('RELAIS',0,None,None,.5,'Le Relais','The Relay')],
 'neuf-cents':[('NEUFCENT',0,108,94,.5,'Neuf-Cents','Nine Hundred')],
 'church-city':[('EGLISE',0,107,93,.5,'Church-City','Church-City'),('RENCDOC',0,102,103,.9,'Le croisement','The crossroads'),('COLONNE',0,None,None,.5,'Les Colonnes','The Columns'),('BALANCO',0,108,90,.65,'La Balançoire','The Swing'),('METEO9',0,107,92,.7,'La Station météo 9','Weather Station 9'),('DEUXPUI',0,None,None,.5,'Deux-Puits','Twin Wells'),('ARRETBU',0,101,100,.75,'L\'arrêt de bus','The bus stop'),('FOSSEPA',0,101,92,.7,'La Fosse aux Paris','The Betting Pit')],
 'kermesse':[('KERMES2',0,88,110,.5,'La Kermesse','The Funfair')],
 'depotville':[('DEPOT1',0,None,None,.5,'Dépôtville : la porte','Junktown: the gate'),('DEPOT2',0,None,None,.5,'Dépôtville : le palais','Junktown: the palace'),('DEPOT3',0,None,None,.5,'Dépôtville : les Darkwater','Junktown: the Darkwaters'),('POMPE2',0,104,91,.6,'La station de pompage','The pumping station'),('CAMPKH2',0,None,None,.5,'Le camp khan','The Khan camp')],
 'eau-claire':[('CARRIE3',0,None,None,.45,'La carrière de Crane','Crane\'s quarry'),('SOURCE2',0,None,None,.5,'La Source','The Spring'),('GUE2',0,None,None,.5,'Le Gué','The Ford'),('DEHORS',0,106,94,.86,'Le ravin','The ravine')],
 'khans':[('CAMPOS2',0,None,None,.5,'Le camp des os','The bone camp'),('HAMEAU2',0,102,113,.5,'Trois-Citernes','Three Cisterns'),('MOTEL',0,None,None,.5,'Le Dino Motel','The Dino Motel')],
 'veilleur':[('SALTFR2',0,None,None,.5,'Saltfork','Saltfork'),('FRERES2',0,None,None,.5,'Les Deux-Frères','The Two Brothers'),('GORGE2',0,94,125,.86,'La gorge','The gorge')]}
NOTE=('Les lieux, tels qu\'on les découvre en arrivant.','The places, as you find them on arrival.')
def image(z): return 'lieu_%s_%d'%(z[0].lower(),z[1])
def centre(c,niv):
    g=[]; tout=[]
    for l in subprocess.run([W,'releve',c],capture_output=True,text=True).stdout.splitlines():
        p=l.split('|')
        if len(p)>8 and p[1]==str(niv): (g if p[2]=='1' else tout).append((int(p[4]),int(p[5])))
    v=g if len(g)>3 else tout or [(100,100)]; m=lambda k:sorted(z[k] for z in v)[len(v)//2]; return m(0),m(1)
def vue(z):
    from PIL import Image
    c,niv,x,y,zoom=z[:5]
    if x is None: x,y=centre(c,niv)
    f=tempfile.mktemp(suffix='.png'); a=[W,'shot',c+'.MAP',str(niv),f,'1000','600',str(x),str(y),str(zoom)]+([] if niv or c=='ABRI47' else ['r']); subprocess.run(a,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    if not os.path.exists(f): return '!!! '+c
    Image.open(f).convert('RGB').save(OUT+image(z)+'.jpg',quality=80,optimize=True); os.remove(f); return '%s %d : %d,%d'%(c,niv,x,y)
if __name__=='__main__':
    L=[z for l in LIEUX.values() for z in l if len(sys.argv)<2 or z[0] in sys.argv[1:]]
    with cf.ThreadPoolExecutor(6) as ex: print('\n'.join(ex.map(vue,L)))
