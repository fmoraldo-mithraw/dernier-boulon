#!/usr/bin/env python3
"""Pose ou enleve l'eclairage HD-2D dans le dossier de Fallout 2.
  python3 hd2d/installe.py DOSSIER             pose (ou met a jour)
  python3 hd2d/installe.py DOSSIER --enleve    remet le sfall et les reglages d'avant
  python3 hd2d/installe.py DOSSIER --si-voulu  pose, sauf si on l'a enleve (pour install.sh)
Tout ce qui est change est garde dans _anciens_mods : le ddraw.dll d'origine, et la valeur de chaque reglage touche."""
import sys,os,re,shutil,hashlib
ICI=os.path.dirname(os.path.abspath(__file__))
SFALL='f2a9d44863c343ef34c25bd1d77b5715'       # le sfall 4.4.8 livre avec le Restoration Project, dont le notre est tire
HD2D=b'HD2D: premiere carte'                    # ce qui reconnait le notre
MODELE='''[HD2D]
; 1 : allume des le depart, 0 : eteint. F11 bascule en jeu.
Actif=1
; Force du flou de profondeur : 0 aucun, 2 a peine visible, 12 comme une maquette
Flou=2
; 1 : flou coupe. F9 bascule en jeu, et le choix est garde ici.
SansFlou=0
; -1 : selon l'heure du jeu ; de 0 (nuit) a 100 (plein jour) pour forcer
Lumiere=-1
; 1 : lumiere calculee a la taille de l'ecran, 0 : avant l'agrandissement (plus leger)
Fin=1
; Touches, en code DirectInput : 87 = F11, 67 = F9
Touche=87
ToucheFlou=67
'''
def lire(f): return open(f,encoding='latin1',newline='').read()
def ecrire(f,s):
    t=f+'.tmp'; open(t,'w',encoding='latin1',newline='').write(s); os.replace(t,f)
def valeur(s,k):
    m=re.search(r'(?m)^'+k+r'=([^\r\n;]*)',s); return m[1].strip() if m else None
def changer(s,k,v): return re.sub(r'(?m)^('+k+r'=)[^\r\n]*',lambda m:m[1]+v,s,count=1)
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')]; o=set(x for x in sys.argv[1:] if x.startswith('--'))
    if len(a)!=1: print(__doc__); return 2
    j=a[0]; dll,dd,hr=(os.path.join(j,n) for n in ('ddraw.dll','ddraw.ini','f2_res.ini')); vieux=os.path.join(j,'_anciens_mods'); avant=os.path.join(vieux,'hd2d_avant.txt'); garde=os.path.join(vieux,'ddraw_avant_hd2d.dll'); refus=os.path.join(vieux,'hd2d_enleve.txt')
    for f in (dll,dd,hr):
        if not os.path.isfile(f): print('HD-2D : pas de',os.path.basename(f),'dans',j); return 2
    b=open(dll,'rb').read(); notre=HD2D in b
    if '--enleve' in o:
        if not notre or not os.path.isfile(garde): print("HD-2D : il n'est pas pose."); return 0
        shutil.copy2(garde,dll); T={dd:lire(dd),hr:lire(hr)}
        for l in lire(avant).splitlines():
            n,k,v=l.split('|'); f=os.path.join(j,n); T[f]=changer(T[f],k,v)
        for f,s in T.items(): ecrire(f,s)
        open(refus,'w').write("L'eclairage HD-2D a ete enleve : install.sh ne le remet pas. Effacer ce fichier, ou lancer hd2d/installe.py, pour le remettre.\n"); print("HD-2D : enleve, sfall et reglages d'avant remis."); return 0
    if '--si-voulu' in o and os.path.isfile(refus): print('HD-2D : enleve a la main, laisse tel quel.'); return 0
    if not notre and hashlib.md5(b).hexdigest()!=SFALL: print("HD-2D : ce ddraw.dll n'est pas le sfall 4.4.8 attendu, rien n'est touche."); return 3
    os.makedirs(vieux,exist_ok=True); neuf=os.path.join(ICI,'ddraw.dll')
    if b!=open(neuf,'rb').read():
        if not notre: shutil.copy2(dll,garde)
        try: shutil.copy2(neuf,dll)
        except OSError: print('HD-2D : ddraw.dll est occupe, le jeu tourne sans doute. Le fermer, puis recommencer.'); return 4
    if not notre:                             # premiere fois : les reglages d'affichage passent du patch haute resolution a sfall
        s,h=lire(dd),lire(hr); double=valeur(h,'SCALE_2X')=='1'; L,H=int(valeur(h,'SCR_WIDTH')),int(valeur(h,'SCR_HEIGHT'))
        # seul le plein ecran de la fenetre change de main ; la vue garde sa taille
        N={dd:[('Mode','6'),('GraphicsWidth',str(L)),('GraphicsHeight',str(H))],hr:[('GRAPHICS_MODE','0'),('SCALE_2X','0'),('SCR_WIDTH',str(L//2 if double else L)),('SCR_HEIGHT',str(H//2 if double else H))]}
        T={dd:s,hr:h}; g=[]
        for f,l in N.items():
            for k,v in l: g.append('|'.join((os.path.basename(f),k,valeur(T[f],k) or ''))); T[f]=changer(T[f],k,v)
        ecrire(avant,'\n'.join(g)+'\n')
        for f,t in T.items(): ecrire(f,t)
    i=os.path.join(j,'hd2d.ini')
    if not os.path.isfile(i): ecrire(i,MODELE.replace('\n','\r\n'))
    if os.path.isfile(refus): os.remove(refus)
    print('HD-2D : pose. F11 allume ou eteint, F9 coupe le flou, reglages dans hd2d.ini.'); return 0
sys.exit(main())
