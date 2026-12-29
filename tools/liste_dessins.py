#!/usr/bin/env python3
"""SHELTER garde dans le dossier data du jeu sa propre copie de critters.lst, qui passe devant celle du mod. Nos dessins ont les numeros 200 a 299 (Slots dans src/Depths.cs) : on les y inscrit, sans toucher aux autres lignes.
  python3 tools/liste_dessins.py DATA/art/critters/critters.lst MOD/art/critters/critters.lst DOSSIER_DES_COPIES"""
import os,sys,shutil,time
A,B=200,300
def lignes(b): return b.decode('latin1').replace('\r','').rstrip('\n').split('\n')
def fusion(a,m):
    """la liste du joueur avec notre bloc, ou None si une de ces places est a quelqu'un d'autre"""
    u,m=lignes(a),lignes(m)
    if len(u)>A and any(x.split(',')[0].lower() not in {y.split(',')[0].lower() for y in m[A:B]}|{'reserv'} for x in u[A:B]): return None
    u=(u[:A]+['reserv,11,1']*(A-len(u)))+m[A:B]+u[B:]; return ('\r\n'.join(u)+'\r\n').encode('latin1')
if __name__=='__main__':
    a,m,old=sys.argv[1:4]
    if os.path.isfile(a):
        x=open(a,'rb').read(); y=fusion(x,open(m,'rb').read())
        if y is None: sys.exit('ARRET : '+a+' a deja autre chose aux numeros 200 a 299.')
        if y!=x: os.makedirs(old,exist_ok=True); shutil.copy2(a,os.path.join(old,'critters_'+time.strftime('%Y%m%d_%H%M%S')+'.lst')); open(a,'wb').write(y); print('data/art/critters/critters.lst : nos dessins inscrits, numeros 200 a 299 (copie de surete dans _anciens_mods)')
