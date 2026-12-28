# -*- coding: utf-8 -*-
"""Nos lieux dans la rubrique Karma de la fiche du personnage : reglage CityRepsList de ddraw.ini (sfall). python3 tools/reputations.py ddraw.ini work/cityreps.txt dossier_de_sauvegarde [--retirer]
Les villes deja reglees restent ; sans reglage, sfall prend celles du jeu, qu'il faut alors ecrire avec les notres. Le reste du fichier ne change pas d'un octet."""
import sys,re,os,shutil,time
JEU="0:47,2:48,1:49,4:50,5:51,3:52,8:53,6:54,7:55,13:56,10:57,11:59,14:61,17:63,19:64,18:65,25:66,9:294,20:308"
def regler(s,nous,retirer=False):
    nl='\r\n' if '\r\n' in s else '\n'; m=re.search(r'(?m)^[ \t]*CityRepsList[ \t]*=[ \t]*([^\r\n;]*)',s); g={x.split(':')[1] for x in nous.split(',')}
    avant=[x.strip() for x in (m.group(1) if m else JEU).split(',') if ':' in x and x.split(':')[1].strip() not in g] or JEU.split(',')
    if retirer: ligne=None if ','.join(avant)==JEU else ','.join(avant)
    else: ligne=','.join(avant+nous.split(','))
    if m:
        if ligne is None: return s[:m.start()]+re.sub(r'^[^\r\n]*\r?\n?','',s[m.start():],count=1)
        return s[:m.start(1)]+ligne+s[m.end(1):]
    if ligne is None: return s
    k=re.search(r'(?m)^;[ \t]*CityRepsList[^\r\n]*\r?\n',s) or re.search(r'(?mi)^\[Misc\][^\r\n]*\r?\n',s)
    if not k: return s.rstrip()+nl+nl+'[Misc]'+nl+'CityRepsList='+ligne+nl
    return s[:k.end()]+'CityRepsList='+ligne+nl+s[k.end():]
if __name__=='__main__':
    f,c,old=sys.argv[1:4]; s=open(f,encoding='latin1',newline='').read(); t=regler(s,open(c).read().strip(),'--retirer' in sys.argv)
    if t!=s: os.makedirs(old,exist_ok=True); shutil.copy2(f,os.path.join(old,'ddraw_'+time.strftime('%Y%m%d_%H%M%S')+'.ini')); open(f,'w',encoding='latin1',newline='').write(t); print('ddraw.ini : reputations de nos lieux sur la fiche du personnage')
