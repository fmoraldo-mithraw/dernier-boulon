#!/usr/bin/env python3
"""Pose ou enleve l'eclairage HD-2D dans le dossier de Fallout 2.
  python3 hd2d/installe.py DOSSIER             pose (ou met a jour)
  python3 hd2d/installe.py DOSSIER --enleve    remet le sfall et les reglages d'avant
  python3 hd2d/installe.py DOSSIER --si-voulu  pose, sauf si on l'a enleve (pour install.sh)
  [--ecran=2560x1440]                          la taille de l'ecran, si on ne la trouve pas
Tout ce qui est change est garde dans _anciens_mods : le ddraw.dll d'origine, et la valeur de chaque reglage touche.
L'installateur Linux se sert de ce fichier (hd2d.py dans son paquet) ; Installateur.cs fait la meme chose en C# (classe Hd) : une regle changee ici se change la-bas."""
import sys,os,re,shutil,subprocess
SFALL='4.4.8'                                   # la version livree avec le Restoration Project 2.4.34, dont la notre est tiree
MARQUE=b'HD2D: premiere carte'                  # ce qui reconnait la notre
ANCIENS='_anciens_mods'; AVANT='hd2d_avant.txt'; GARDE='ddraw_avant_hd2d.dll'; REFUS='hd2d_enleve.txt'
class Impossible(Exception): pass               # 'sfall', 'directx' ou 'occupe'
def simple(base,*n): return os.path.join(base,*n)
def lire(f): return open(f,encoding='latin1',newline='').read()
def ecrire(f,s):
    if os.path.isfile(f) and not os.access(f,os.W_OK): os.chmod(f,0o644)
    t=f+'.tmp'; open(t,'w',encoding='latin1',newline='').write(s); os.replace(t,f)
def octets(f):
    with open(f,'rb') as o: return o.read()
def valeur(s,k):
    m=re.search(r'(?m)^[ \t]*'+k+r'[ \t]*=([^\r\n;]*)',s); return m[1].strip() if m else ''
def changer(s,k,v): return re.sub(r'(?m)^([ \t]*'+k+r'[ \t]*=)[^\r\n]*',lambda m:m[1]+v,s,count=1)
def version(b):
    i=b.find('FileVersion'.encode('utf-16le')); return b[i+22:i+70].decode('utf-16le','ignore').strip('\0').split('\0')[0].strip() if i>=0 else ''
def pose(j,ci=simple): f=ci(j,'ddraw.dll'); return os.path.isfile(f) and MARQUE in octets(f)
def affichage(L,H,double,fenetre,ecran):
    """mode de sfall, taille a l'ecran, taille de la vue. La vue du joueur est gardee, sauf si elle n'a pas la forme de l'ecran (elle serait etiree)."""
    v=(L//2,H//2) if double else (L,H)
    if ecran is None: return ('5' if fenetre else '6'),(L,H),v
    if fenetre and (L<ecran[0] or H<ecran[1]): return '5',(L,H),v
    if abs(v[0]*ecran[1]-v[1]*ecran[0])*100>v[1]*ecran[0]:
        k=min((k for k in range(1,7) if ecran[0]%k==0 and ecran[1]%k==0 and ecran[1]//k>=480),key=lambda k:abs(ecran[1]//k-720),default=1); v=(ecran[0]//k,ecran[1]//k)
    return '6',ecran,v
def taille_ecran():
    if sys.platform=='win32':
        import ctypes
        try: ctypes.windll.user32.SetProcessDPIAware(); return ctypes.windll.user32.GetSystemMetrics(0),ctypes.windll.user32.GetSystemMetrics(1)
        except Exception: return None
    try: t=subprocess.run(['xrandr','--current'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=5).stdout.decode('latin1')
    except (OSError,subprocess.SubprocessError): t=''
    m=re.search(r'(?m)\bconnected primary (\d+)x(\d+)\+',t) or re.search(r'(?m)\bconnected (\d+)x(\d+)\+',t)
    return (int(m[1]),int(m[2])) if m else None
def directx(j,ci=simple,autres=()):
    ou=[j,os.path.join(os.environ.get('WINDIR','C:\\Windows'),'SysWOW64')]+list(autres)
    return any(os.path.isfile(ci(d,'d3dx9_43.dll')) for d in ou if os.path.isdir(d))
def poser(j,neuf,modele,ecran=None,ci=simple,autres=()):
    """neuf : notre ddraw.dll, modele : hd2d.ini (octets). Rend True si quelque chose a change."""
    dll,dd,hr=(ci(j,n) for n in ('ddraw.dll','ddraw.ini','f2_res.ini')); vieux=ci(j,ANCIENS)
    if not all(os.path.isfile(f) for f in (dll,dd,hr)): raise Impossible('sfall')
    b=octets(dll); notre=MARQUE in b
    if not notre and version(b)!=SFALL: raise Impossible('sfall')
    if not directx(j,ci,autres): raise Impossible('directx')
    os.makedirs(vieux,exist_ok=True)
    if b!=neuf:
        if not notre: shutil.copy2(dll,os.path.join(vieux,GARDE))
        try:
            if not os.access(dll,os.W_OK): os.chmod(dll,0o644)
            with open(dll,'r+b') as o: o.write(neuf); o.truncate()
        except OSError: raise Impossible('occupe')
    if not notre:                             # premiere fois : l'affichage passe du patch haute resolution a sfall
        T={dd:lire(dd),hr:lire(hr)}; V=lambda k:valeur(T[hr],k); N=lambda k,d:int(V(k)) if V(k).isdigit() else d
        m,e,v=affichage(N('SCR_WIDTH',1280),N('SCR_HEIGHT',720),V('SCALE_2X')=='1',V('WINDOWED')=='1' and V('WINDOWED_FULLSCREEN')!='1',ecran); g=[]
        for f,l in ((dd,(('Mode',m),('GraphicsWidth',e[0]),('GraphicsHeight',e[1]))),(hr,(('GRAPHICS_MODE',0),('SCALE_2X',0),('SCR_WIDTH',v[0]),('SCR_HEIGHT',v[1])))):
            for k,x in l: g.append('|'.join((os.path.basename(f).lower(),k,valeur(T[f],k)))); T[f]=changer(T[f],k,str(x))
        ecrire(os.path.join(vieux,AVANT),'\n'.join(g)+'\n')
        for f,t in T.items(): ecrire(f,t)
    i=ci(j,'hd2d.ini')
    if not os.path.isfile(i): open(i,'wb').write(modele)
    r=os.path.join(vieux,REFUS)
    if os.path.isfile(r): os.remove(r)
    return b!=neuf or not notre
def enlever(j,ci=simple):
    """Rend True s'il etait pose. Les autres reglages, changes depuis, restent comme ils sont."""
    vieux=ci(j,ANCIENS); garde=os.path.join(vieux,GARDE); avant=os.path.join(vieux,AVANT)
    if not pose(j,ci) or not os.path.isfile(garde): return False
    dll=ci(j,'ddraw.dll')
    try:
        with open(dll,'r+b') as o: o.write(octets(garde)); o.truncate()
    except OSError: raise Impossible('occupe')
    T={}
    for l in (lire(avant) if os.path.isfile(avant) else '').splitlines():
        n,k,v=l.split('|'); f=ci(j,n); T[f]=changer(T.get(f) or lire(f),k,v)
    for f,s in T.items(): ecrire(f,s)
    open(os.path.join(vieux,REFUS),'w').write("L'eclairage HD-2D a ete enleve : install.sh ne le remet pas. Lancer hd2d/installe.py pour le remettre.\n"); return True
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')]; o=[x for x in sys.argv[1:] if x.startswith('--')]
    if len(a)!=1: print(__doc__); return 2
    j=a[0]; ici=os.path.dirname(os.path.abspath(__file__)); e=next((tuple(map(int,x[8:].split('x'))) for x in o if x.startswith('--ecran=')),None) or taille_ecran()
    try:
        if '--enleve' in o: print("HD-2D : enleve, sfall et reglages d'avant remis." if enlever(j) else "HD-2D : il n'est pas pose."); return 0
        if '--si-voulu' in o and os.path.isfile(os.path.join(j,ANCIENS,REFUS)): print('HD-2D : enleve a la main, laisse tel quel.'); return 0
        poser(j,octets(os.path.join(ici,'ddraw.dll')),octets(os.path.join(ici,'hd2d.ini')),e); print('HD-2D : pose. F11 allume ou eteint, Ctrl + F11 coupe le flou, reglages dans hd2d.ini.'); return 0
    except Impossible as x: print('HD-2D : pas pose. '+{'sfall':"Ce n'est pas le sfall "+SFALL+' attendu, ou un de ses fichiers manque.','directx':'Il manque d3dx9_43.dll (DirectX de juin 2010).','occupe':'ddraw.dll est occupe : fermer le jeu, puis recommencer.'}[str(x)]); return 3
if __name__=='__main__': sys.exit(main())
