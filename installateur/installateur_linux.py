# -*- coding: utf-8 -*-
"""Installateur Linux du mod « Dernier Boulon » : le meme travail qu'Installateur.cs, en Python 3, sans rien a installer.
paquet_linux.sh en fait un seul fichier executable (un petit script sh, puis cette page et le mod dans un zip que Python sait lancer).
Il ne supprime rien : l'ancienne version du mod part dans « _anciens_mods », et chaque fichier de reglages modifie y laisse une copie.
Fenetres : zenity ou kdialog s'il y en a un, sinon le terminal."""
import sys,os,re,io,time,zlib,shutil,struct,hashlib,zipfile,threading,subprocess,urllib.request,locale
VERSION='alpha 3'; MOD='dernier_boulon'; ANCIENS='_anciens_mods'; STEAM='38410'
RPU='rpu_v2.4.34.zip'; RPU_SHA='b8f8a9c900a553c4e781e74bcf805f5663bc37b3633ebfbebfc928b70470285e'; RPU_MO=867
TRAD='rpu_v2.4.34_translations.zip'; TRAD_SHA='cc9ca1e12e477cbf4cd0156097d4b9185f370033e5ac8ce9c4ef16f741b45644'; TRAD_MO=141
SITE='https://github.com/BGforgeNet/Fallout2_Restoration_Project/releases/download/v2.4.34/'
OPTIONS='WINEDLLOVERRIDES="ddraw=n,b" %command%'
LANGUES=[('fr','Français'),('en','English'),('de','Deutsch'),('es','Español'),('it','Italiano'),('pl','Polski'),('pt','Português'),('ru','Русский'),('cs','Čeština'),('hu','Magyar')]
class Refus(Exception): pass
class Arret(Exception): pass
ICI=zipfile.ZipFile(sys.argv[0]) if zipfile.is_zipfile(sys.argv[0]) else None
def ressource(n):
    if ICI: return ICI.read(n)
    return open(os.path.join(os.path.dirname(os.path.abspath(__file__)),n),'rb').read()
if not ICI: sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','hd2d'))
try: import hd2d                                  # hd2d/installe.py, sous ce nom dans le paquet
except ImportError: import installe as hd2d
# ---- les textes : langues.txt, comme sous Windows ; l'anglais y sert de cle, et de repli
TEXTES={}; un=None
for l in ressource('langues.txt').decode('utf-8').splitlines():
    if l.startswith('= '): un=TEXTES.setdefault(l[2:],{})
    elif un is not None and len(l)>3 and l[2]==' ' and not l.startswith('#'): un[l[:2]]=l[3:]
def connue(l): return l[:2].lower() if l and l[:2].lower() in dict(LANGUES) else 'en'
LANGUE=connue(os.environ.get('LC_ALL') or os.environ.get('LC_MESSAGES') or os.environ.get('LANG') or 'en')
def S(en,*v):
    x=TEXTES.get(en,{}).get(LANGUE,en).replace('\\n','\n')
    for i,a in enumerate(v): x=x.replace('{%d}'%i,str(a))
    return x
JOURNAL=os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache'),'dernier_boulon','installation.log')
def noter(m):
    try:
        os.makedirs(os.path.dirname(JOURNAL),exist_ok=True)
        with open(JOURNAL,'a',encoding='utf-8') as f: f.write(time.strftime('%Y-%m-%d %H:%M:%S ')+m+'\n')
    except OSError: pass
AVANCE=[lambda p,m:None]; STOP=[False]
def dire(m): noter(m); AVANCE[0](None,m)
def avance(p):
    if STOP[0]: raise Arret()
    AVANCE[0](p,None)
# ---- sous Linux la casse compte, mais pas pour Wine : on cherche chaque nom sans en tenir compte
def ci(base,*noms):
    for n in noms:
        p=os.path.join(base,n)
        if not os.path.lexists(p):
            try: p=next((os.path.join(base,x) for x in sorted(os.listdir(base)) if x.lower()==n.lower()),p)
            except OSError: pass
        base=p
    return base
def est_le_jeu(d): return bool(d) and all(os.path.isfile(ci(d,x)) for x in ('master.dat','critter.dat')) and any(os.path.isfile(ci(d,x)) for x in ('fallout2.exe','fallout2hr.exe'))
def steams():
    m=os.path.expanduser('~'); vus=[]
    for r in ('.steam/steam','.steam/root','.local/share/Steam','.var/app/com.valvesoftware.Steam/.local/share/Steam','.var/app/com.valvesoftware.Steam/data/Steam','snap/steam/common/.local/share/Steam'):
        r=os.path.realpath(os.path.join(m,r))
        if os.path.isdir(r) and r not in vus: vus.append(r)
    for r in list(vus):
        try: t=open(ci(r,'steamapps','libraryfolders.vdf'),encoding='utf-8',errors='replace').read()
        except OSError: continue
        for b in re.findall(r'"path"\s+"([^"]+)"',t):
            b=os.path.realpath(b.replace('\\\\','\\'))
            if os.path.isdir(b) and b not in vus: vus.append(b)
    return vus
def chercher():
    m=os.path.expanduser('~'); ici=os.path.dirname(os.path.abspath(sys.argv[0])); ou=[ici,os.path.dirname(ici),os.getcwd()]+[ci(s,'steamapps','common','Fallout 2') for s in steams()]
    for r in ('Games','Games/Heroic','GOG Games','Jeux','.wine/drive_c/GOG Games','.wine/drive_c/Program Files (x86)/GOG Galaxy/Games','.wine/drive_c/Program Files (x86)/BlackIsle','.wine/drive_c/Games'):
        for n in ('Fallout 2','Fallout2','Fallout II','fallout-2'): ou.append(ci(m,*(r.split('/')+[n])))
    ou+=[os.path.join(m,'Games',x,'drive_c','GOG Games','Fallout 2') for x in (os.listdir(os.path.join(m,'Games')) if os.path.isdir(os.path.join(m,'Games')) else [])]
    return next((os.path.realpath(d) for d in ou if est_le_jeu(d)),'')
def rpu_present(j): return os.path.isfile(ci(j,'mods','rpu.dat'))
def mod_present(j): return os.path.isdir(ci(j,'mods',MOD))
def programmes():
    for p in os.listdir('/proc') if os.path.isdir('/proc') else []:
        if p.isdigit() and int(p)!=os.getpid():
            try: yield open('/proc/'+p+'/cmdline','rb').read().split(b'\0')[0].decode('utf-8','replace').replace('\\','/').rsplit('/',1)[-1].lower()
            except OSError: pass
def jeu_lance(): return any(n in ('fallout2.exe','fallout2hr.exe') for n in programmes())
def inscriptible(j): return os.access(j,os.W_OK) and (not os.path.isdir(ci(j,'mods')) or os.access(ci(j,'mods'),os.W_OK))
def du_dat(dat,nom):
    """un fichier d'une archive .dat de Fallout 2 (l'arbre est a la fin du fichier), ou None"""
    with open(dat,'rb') as f:
        f.seek(-8,2); arbre,taille=struct.unpack('<II',f.read(8)); f.seek(taille-arbre-8); a=io.BytesIO(f.read(arbre)); n,=struct.unpack('<I',a.read(4))
        for _ in range(n):
            k,=struct.unpack('<I',a.read(4)); e=a.read(k).decode('latin1'); serre,vraie,stockee,ou=struct.unpack('<BIII',a.read(13))
            if e.lstrip('\\').lower()==nom.lower(): f.seek(ou); b=f.read(stockee); return zlib.decompress(b) if serre else b
def lignes(b):
    l=[re.split('[#;]',z)[0].strip().lower() for z in b.decode('latin1').replace('\r','').split('\n')]
    while l and not l[-1]: l.pop()
    return l
PAQUET=[None]
def paquet():
    if not PAQUET[0]: PAQUET[0]=zipfile.ZipFile(io.BytesIO(ressource('mod.zip')))
    return PAQUET[0]
def listes_accordees(j):
    """le mod prolonge la liste des scripts du RPU : si celle du jeu a change, les numeros ne tombent plus juste. Rend '' ou la raison."""
    a=du_dat(ci(j,'mods','rpu.dat'),'scripts\\scripts.lst')
    if a is None: return 'scripts.lst'
    a=lignes(a); b=lignes(paquet().read('scripts/scripts.lst'))
    if len(a)>len(b): return '%d > %d'%(len(a),len(b))
    return next(('%d : %s / %s'%(i+1,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y),'')
# ---- les reglages
def jour(): return time.strftime('%Y%m%d_%H%M%S')
def libre(d,n,x=''):
    p=os.path.join(d,n+'_'+jour()); i=1; q=p+x
    while os.path.lexists(q): i+=1; q='%s_%d%s'%(p,i,x)
    return q
def garder(j,f):
    if os.path.isfile(f):
        d=ci(j,ANCIENS); os.makedirs(d,exist_ok=True); n,x=os.path.splitext(os.path.basename(f)); shutil.copy2(f,libre(d,n,x))
def lire(f): return open(f,encoding='latin1',newline='').read() if os.path.isfile(f) else ''
def ecrire(f,t):
    if os.path.isfile(f) and not os.access(f,os.W_OK): os.chmod(f,0o644)
    with open(f,'w',encoding='latin1',newline='') as o: o.write(t)
def ordonner(t,poser):
    l=[z for z in t.replace('\r','').split('\n') if z.strip().lower()!=MOD]
    while l and not l[-1].strip(): l.pop()
    return '\r\n'.join(l+([MOD] if poser else []))+'\r\n'
def section(t,s,poser):
    s=s.strip(); titre=s[:s.index(']')+1]; t=re.sub(r'(?ms)^'+re.escape(titre)+r'.*?(?=^\[|\Z)',lambda m:'',t).rstrip(); s=re.sub('\r?\n','\r\n',s) if poser else ''
    return '\r\n\r\n'.join(x for x in (t,s) if x)+'\r\n'
VILLES_DU_JEU='0:47,2:48,1:49,4:50,5:51,3:52,8:53,6:54,7:55,13:56,10:57,11:59,14:61,17:63,19:64,18:65,25:66,9:294,20:308'
def villes(s,nous,poser):
    """la rubrique Karma de la fiche du personnage : CityRepsList de ddraw.ini, comme tools/reputations.py"""
    nl='\r\n' if '\r\n' in s else '\n'; m=re.search(r'(?m)^[ \t]*CityRepsList[ \t]*=[ \t]*([^\r\n;]*)',s); g={x.split(':')[1] for x in nous.split(',')}
    avant=[x.strip() for x in (m.group(1) if m else VILLES_DU_JEU).split(',') if ':' in x and x.split(':')[1].strip() not in g] or VILLES_DU_JEU.split(',')
    ligne=','.join(avant+(nous.split(',') if poser else []))
    if not poser and ligne==VILLES_DU_JEU: ligne=None
    if m: return s[:m.start()]+re.sub(r'^[^\r\n]*\r?\n?','',s[m.start():],count=1) if ligne is None else s[:m.start(1)]+ligne+s[m.end(1):]
    if ligne is None: return s
    k=re.search(r'(?m)^;[ \t]*CityRepsList[^\r\n]*\r?\n',s) or re.search(r'(?mi)^\[Misc\][^\r\n]*\r?\n',s)
    return s[:k.end()]+'CityRepsList='+ligne+nl+s[k.end():] if k else s.rstrip()+nl+nl+'[Misc]'+nl+'CityRepsList='+ligne+nl
def reglages(j,poser):
    f=ci(j,'mods','mods_order.txt')
    if os.path.isfile(f): garder(j,f); ecrire(f,ordonner(lire(f),poser))
    if poser: dire(S('mods_order.txt: the mod is on the last line.'))
    f=ci(j,'mods','elevators.ini')
    if poser or os.path.isfile(f): garder(j,f); ecrire(f,section(lire(f),ressource('elevators.ini').decode('latin1'),poser))
    if poser: dire(S('elevators.ini: panel of the bunker lift added.'))
    f=ci(j,'ddraw.ini')
    if os.path.isfile(f):
        a=lire(f); b=villes(a,ressource('cityreps.txt').decode('latin1').strip(),poser)
        if a!=b: garder(j,f); ecrire(f,b)
# ---- installer, enlever
def verifier(j):
    if not est_le_jeu(j): raise Refus(S('This is not a Fallout 2 folder: master.dat, critter.dat or fallout2.exe is missing.'))
    if jeu_lance(): raise Refus(S('Fallout 2 is running. Close it, then try again.'))
    if not inscriptible(j): raise Refus(S('Cannot write to this folder.'))
def sha(f,part=None):
    h=hashlib.sha256(); t=max(1,os.path.getsize(f)); n=0
    with open(f,'rb') as o:
        for b in iter(lambda:o.read(1<<20),b''):
            h.update(b); n+=len(b)
            if part: avance(100*n//t)
    return h.hexdigest()
def installer(j,force=False,hd=None):
    verifier(j)
    if not rpu_present(j): raise Refus(S('The Restoration Project (RPU) is missing: the mod cannot work without it.'))
    mods=ci(j,'mods')
    if not os.path.isfile(ci(mods,'mods_order.txt')): raise Refus(S('mods\\mods_order.txt is missing. Start Fallout 2 once, close it, then try again.'))
    pq=listes_accordees(j)
    if pq:
        dire('RPU scripts.lst : '+pq)
        if not force: raise Refus(S('This version of the Restoration Project is not the one the mod was made for (RPU 2.4.34): its script lists differ, and the game would run the wrong ones.'))
    # le dossier data du jeu passe devant les mods : une liste de personnages trop courte y ferait planter le jeu
    l=ci(j,'data','proto','critters','critters.lst')
    if os.path.isfile(l):
        a=len(lignes(open(l,'rb').read())); b=len(lignes(paquet().read('proto/critters/critters.lst')))
        if a<b: raise Refus(S('Another tool left a character list that is too short in {0} ({1} lines, {2} needed). Move that file elsewhere, then try again.',l,a,b))
    # une copie de la liste des dessins, laissee par SHELTER : nos numeros (200 a 299) y sont inscrits aussi (tools/liste_dessins.py)
    da=ci(j,'data','art','critters','critters.lst')
    if os.path.isfile(da):
        x=open(da,'rb').read(); u=x.decode('latin1').replace('\r','').rstrip('\n').split('\n'); m=paquet().read('art/critters/critters.lst').decode('latin1').replace('\r','').rstrip('\n').split('\n'); ours={y.split(',')[0].lower() for y in m[200:300]}|{'reserv'}
        if any(y.split(',')[0].lower() not in ours for y in u[200:300]): raise Refus(S('Another tool already uses the picture numbers 200 to 299 in {0}. Move that file elsewhere, then try again.',da))
        y=('\r\n'.join(u[:200]+['reserv,11,1']*(200-len(u))+m[200:300]+u[300:])+'\r\n').encode('latin1')
        if y!=x: garder(j,da); open(da,'wb').write(y)
    but=ci(mods,MOD); neuf=os.path.join(mods,MOD+'.nouveau')
    if os.path.isdir(neuf): shutil.rmtree(neuf)   # le reste d'une installation interrompue : ce dossier n'est jamais qu'a nous
    dire(S('Copying the mod files...')); z=paquet(); sommes={x[66:]:x[:64] for x in z.read('sommes.txt').decode('utf-8').splitlines() if len(x)>66}
    try:
        tout=[e for e in z.infolist() if not e.is_dir() and e.filename!='sommes.txt']
        if len(tout)!=len(sommes): raise OSError('%d / %d'%(len(tout),len(sommes)))
        for i,e in enumerate(tout):
            f=os.path.normpath(os.path.join(neuf,e.filename))
            if not f.startswith(neuf+os.sep) or e.filename not in sommes: raise Refus(e.filename)
            os.makedirs(os.path.dirname(f),exist_ok=True); b=z.read(e)
            with open(f,'wb') as o: o.write(b)
            avance(60*(i+1)//len(tout))
        dire(S('Checking the {0} files...',len(tout)))
        for i,(n,h) in enumerate(sommes.items()):
            if sha(os.path.join(neuf,n))!=h: raise OSError(S('Damaged file: {0}',n))
            avance(60+35*(i+1)//len(tout))
    except BaseException: shutil.rmtree(neuf,ignore_errors=True); raise
    vieux=None
    if os.path.isdir(but): d=ci(j,ANCIENS); os.makedirs(d,exist_ok=True); vieux=libre(d,MOD); os.rename(but,vieux); dire(S('Previous version kept in {0}',vieux))
    try: os.rename(neuf,os.path.join(mods,MOD))
    except OSError:
        if vieux: os.rename(vieux,but)
        raise
    reglages(j,True)
    for n in sommes:
        if not n.startswith('maps/') and os.path.isfile(ci(j,'data',*n.split('/'))): dire(S("Warning, this file takes precedence over the mod's: {0}",'data/'+n))
    hd_regler(j,hd_pose(j) if hd is None else hd)      # None : le laisser comme il est, a jour s'il est pose
    AVANCE[0](100,None); dire(S('Last Bolt {0} is installed.',VERSION))
# ---- l'eclairage HD-2D : un sfall modifie, livre dans le dossier hd2d du mod (hd2d/installe.py fait le travail)
def hd_pose(j): return hd2d.pose(j,ci)
def hd_regler(j,veut):
    """pose (ou met a jour) ou enleve. Rend '' ou la raison pour laquelle il n'est pas pose."""
    d=ci(j,'mods',MOD,'hd2d')
    try:
        if not veut:
            if hd2d.enlever(j,ci): dire(S('HD-2D lighting removed: sfall and your display settings are back as they were.'))
        elif os.path.isdir(d):
            p=prefixe(j); w=[ci(p,'drive_c','windows',x) for x in ('syswow64','system32')] if p else []
            hd2d.poser(j,open(os.path.join(d,'ddraw.dll'),'rb').read(),open(os.path.join(d,'hd2d.ini'),'rb').read(),hd2d.taille_ecran(),ci,w); dire(S('HD-2D lighting is in place. Your previous display settings are kept, and come back if you remove it.'))
        return ''
    except hd2d.Impossible as e:
        if str(e)=='occupe': raise Refus(S('Fallout 2 is running. Close it, then try again.'))
        m=S('The mod is installed, but not the HD-2D lighting: it needs sfall 4.4.8, the version that comes with the Restoration Project 2.4.34.') if str(e)=='sfall' else S("The mod is installed, but not the HD-2D lighting: d3dx9_43.dll is missing. Install Microsoft's DirectX End-User Runtimes (June 2010), then run this setup again.")
        dire(m); return m
def enlever(j):
    verifier(j); but=ci(j,'mods',MOD)
    if not os.path.isdir(but): raise Refus(S('The mod is not installed here.'))
    d=ci(j,ANCIENS); os.makedirs(d,exist_ok=True); la=libre(d,MOD); os.rename(but,la); reglages(j,False); hd_regler(j,False); AVANCE[0](100,None); dire(S('Mod removed. It is kept in {0}',la))
# ---- Wine et Proton : sfall est un ddraw.dll a cote du jeu, que Wine ignore tant qu'on ne le lui demande pas
def prefixe(j):
    """le dossier Wine de ce jeu, ou None"""
    p=j.split(os.sep)
    if 'drive_c' in p: return os.sep.join(p[:p.index('drive_c')])
    if 'steamapps' in [x.lower() for x in p]:
        k=[x.lower() for x in p].index('steamapps'); d=os.path.join(os.sep.join(p[:k+1]),'compatdata',STEAM,'pfx')
        if os.path.isdir(d): return d
    w=os.environ.get('WINEPREFIX')
    return w if w and os.path.isdir(w) else None
def surcharge_ici(j):
    p=prefixe(j); f=os.path.join(p,'user.reg') if p else ''
    if not os.path.isfile(f): return None,False
    m=re.search(r'(?ms)^\[Software\\\\Wine\\\\DllOverrides\][^\n]*\n(.*?)(?=^\[|\Z)',open(f,encoding='utf-8',errors='surrogateescape',newline='').read()); return f,bool(m and re.search(r'(?mi)^"\*?ddraw(\.dll)?"="native',m.group(1)))
def surcharger(j):
    """ecrit ddraw=native,builtin dans le registre de ce jeu. Rend True si c'est fait."""
    f,deja=surcharge_ici(j)
    if deja: return True
    if not f or any(n.startswith('wineserver') for n in programmes()): return False
    s=open(f,encoding='utf-8',errors='surrogateescape',newline='').read(); shutil.copy2(f,f+'.avant_dernier_boulon'); m=re.search(r'(?m)^\[Software\\\\Wine\\\\DllOverrides\][^\n]*\n(#[^\n]*\n)*',s)
    k='"ddraw"="native,builtin"\n'
    if m: i=m.end(); j2=re.search(r'(?m)^\[',s[i:]); fin=i+(j2.start() if j2 else len(s[i:])); s=s[:i]+k+re.sub(r'(?mi)^"\*?ddraw(\.dll)?"=[^\n]*\n','',s[i:fin])+s[fin:]
    else: s=s.rstrip('\n')+'\n\n[Software\\\\Wine\\\\DllOverrides] %d\n'%int(time.time())+k
    with open(f,'w',encoding='utf-8',errors='surrogateescape',newline='') as o: o.write(s)
    dire(S('Done: ddraw is set to "native, builtin" in {0}',f)); return True
def conseil(): return S('Fallout 2 only loads sfall under Wine or Proton with one setting. Add this to the launch options of the game (in Steam: Properties, General):\\n\\n{0}\\n\\nOutside Steam, set the same variable before you start the game, or choose ddraw "native, builtin" in winecfg.',OPTIONS)
# ---- le Restoration Project, comme son guide pour Linux le demande : noms en minuscules, archive par-dessus le jeu, puis son propre script
def telecharger(nom,somme,url=None):
    d=os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache'),'dernier_boulon'); os.makedirs(d,exist_ok=True); f=os.path.join(d,nom); url=url or (os.environ.get('BOULON_RPU') or SITE)+nom
    if os.path.isfile(f):
        dire(S('Checking the file already downloaded...'))
        if sha(f,True)==somme: return f
    dire(S('Downloading {0}',url)); q=urllib.request.Request(url,headers={'User-Agent':'installateur-fallout2'})
    with urllib.request.urlopen(q,timeout=60) as r,open(f+'.part','wb') as o:
        t=int(r.headers.get('Content-Length') or 0); n=0
        if t and shutil.disk_usage(d).free<t+(200<<20): raise Refus(S('Not enough room on drive {0}',d))
        for b in iter(lambda:r.read(1<<18),b''): o.write(b); n+=len(b); avance(100*n//t if t else 0)
    dire(S('Checking the download...'))
    if sha(f+'.part',True)!=somme: os.remove(f+'.part'); raise Refus(S('The downloaded file is not the one that was expected. It was not started.'))
    os.replace(f+'.part',f); return f
def minuscules(j):
    dire(S('Putting the file names in lower case...')); faire=[]
    for d,ds,fs in os.walk(j,topdown=False):
        noms=ds+fs
        if len({n.lower() for n in noms})<len(noms): raise Refus(S('Two files have the same name in {0}, give or take the capitals. Nothing was changed.',d))
        faire+=[(d,n) for n in noms if n!=n.lower()]
    for d,n in faire: os.rename(os.path.join(d,n),os.path.join(d,n.lower()))
def casse_compte(j):
    a=os.path.join(j,'.essai_boulon'); open(a,'w').close(); r=not os.path.exists(os.path.join(j,'.ESSAI_BOULON')); os.remove(a); return r
def langue_du_jeu(j):
    m=re.search(r'(?mi)^language=(\w+)',lire(ci(j,'fallout2.cfg'))); return m.group(1).lower() if m else 'english'
def poser_rpu(j,sommes=(RPU_SHA,TRAD_SHA)):
    verifier(j); lg=langue_du_jeu(j); f=telecharger(RPU,sommes[0]); t=telecharger(TRAD,sommes[1]) if lg!='english' else None
    if shutil.disk_usage(j).free<(3<<30): raise Refus(S('Not enough room on drive {0}',j))
    if casse_compte(j): minuscules(j)
    dire(S('Unpacking the Restoration Project...'))
    with zipfile.ZipFile(f) as z:
        l=z.infolist()
        for i,e in enumerate(l):
            if STOP[0] and i==0: raise Arret()
            z.extract(e,j); AVANCE[0](95*(i+1)//len(l),None)   # une fois commence, on va au bout
    if t:
        with zipfile.ZipFile(t) as z:
            for e in z.namelist():
                n=os.path.basename(e).lower()
                if n.endswith('.dat') and lg in n:
                    with z.open(e) as a,open(os.path.join(ci(j,'mods'),n),'wb') as b: shutil.copyfileobj(a,b)
    r=subprocess.run(['bash','./rpu-install.sh'],cwd=j,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL); m=r.stdout.decode('utf-8','replace').strip(); noter(m)
    if r.returncode or not rpu_present(j): raise Refus(S("The Restoration Project's own script stopped: {0}",m[-400:]))
    AVANCE[0](100,None); dire(S('The Restoration Project is installed. You can now install the mod.'))
# ---- les fenetres
def environnement():
    """une langue que le systeme n'a pas laisserait les fenetres refuser nos accents"""
    e=dict(os.environ)
    try: locale.setlocale(locale.LC_ALL,''); bon='utf' in locale.nl_langinfo(locale.CODESET).lower()
    except locale.Error: bon=False
    if not bon: e['LC_ALL']='C.UTF-8'
    return e
class Muet(Exception): pass   # l'outil de fenetres ne marche pas ici
class Terminal:
    def message(s,t,grave=False): print('\n'+t+'\n')
    def question(s,t):
        while True:
            r=input('\n'+t+'\n[y/n] > ').strip().lower()
            if r[:1] in ('y','o','j','s','t','д','a','i'): return True
            if r[:1] in ('n','н'): return False
    def dossier(s,ou): return os.path.expanduser(input(S('Pick the Fallout 2 folder (the one with master.dat)')+'\n> ').strip().strip('"\'')) or ou
    def choix(s,titre,t,l):
        print('\n== '+titre+' ==\n'+t+'\n'); [print('  %d. %s'%(i,x)) for i,(k,x) in enumerate(l,1)]
        while True:
            r=input('> ').strip()
            if r.isdigit() and 1<=int(r)<=len(l): return l[int(r)-1][0]
    def travail(s,titre,f):
        vu=[-1]
        def a(p,m):
            if m: print(('\r' if vu[0]>=0 else '')+m+' '*20); vu[0]=-1
            elif p is not None and p!=vu[0] and sys.stdout.isatty(): vu[0]=p; print('\r%3d %%'%p,end='',flush=True)
        AVANCE[0]=a
        try: return f()
        except KeyboardInterrupt: raise Arret()
class Zenity:
    def z(s,*a):
        r=subprocess.run(['zenity']+list(a),stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=environnement())
        if r.returncode not in (0,1,5): noter('zenity %d : %s'%(r.returncode,r.stderr.decode('utf-8','replace')[-300:])); raise Muet()
        return r.returncode,r.stdout.decode('utf-8').rstrip('\n')
    def message(s,t,grave=False): s.z('--error' if grave else '--info','--no-markup','--width=480','--title='+TITRE(),'--text='+t)
    def question(s,t): return s.z('--question','--no-markup','--width=520','--title='+TITRE(),'--text='+t)[0]==0
    def dossier(s,ou): c,o=s.z('--file-selection','--directory','--title='+S('Pick the Fallout 2 folder (the one with master.dat)'),*(['--filename='+ou+'/'] if ou else [])); return o if c==0 and o else ou
    def choix(s,titre,t,l):
        t=t.replace('&','&amp;').replace('<','&lt;')
        c,o=s.z('--list','--title='+titre,'--text='+t,'--hide-header','--hide-column=1','--print-column=1','--column=k','--column=v','--width=640','--height=460','--cancel-label='+S('Close'),*[y for x in l for y in x]); return o.split('|')[0] if c==0 and o else ('' if c==0 else None)
    def travail(s,titre,f):
        p=subprocess.Popen(['zenity','--progress','--title='+titre,'--text=...','--width=560','--auto-close','--cancel-label='+S('Stop')],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL,env=environnement()); STOP[0]=False
        def a(q,m):
            if p.poll() is not None: STOP[0]=True; return
            try: p.stdin.write((('# '+m if m else str(min(q,99)))+'\n').encode('utf-8')); p.stdin.flush()
            except OSError: STOP[0]=True
        AVANCE[0]=a
        try: return f()
        finally:
            AVANCE[0]=lambda q,m:None; STOP[0]=False
            try: p.stdin.write(b'100\n'); p.stdin.close()
            except OSError: pass
            try: p.wait(5)
            except subprocess.TimeoutExpired: p.terminate()
class Kdialog(Terminal):
    def k(s,*a): r=subprocess.run(['kdialog','--title',TITRE()]+list(a),stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,env=environnement()); return r.returncode,r.stdout.decode('utf-8').rstrip('\n')
    def message(s,t,grave=False): s.k('--error' if grave else '--msgbox',t)
    def question(s,t): return s.k('--yesno',t)[0]==0
    def dossier(s,ou): c,o=s.k('--getexistingdirectory',ou or os.path.expanduser('~')); return o if c==0 and o else ou
    def choix(s,titre,t,l): c,o=s.k('--menu',t,*[y for x in l for y in x]); return o if c==0 else None
    def travail(s,titre,f):
        def a(q,m):
            if m: subprocess.Popen(['kdialog','--title',TITRE(),'--passivepopup',m,'4'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        AVANCE[0]=a; return f()
def TITRE(): return S('Last Bolt - setup ({0})',VERSION)
def fenetres():
    if (os.environ.get('DISPLAY') or os.environ.get('WAYLAND_DISPLAY')) and '--terminal' not in sys.argv:
        for n,c in (('zenity',Zenity),('kdialog',Kdialog)):
            if shutil.which(n): return c()
    return Terminal()
def etat(j):
    ok=est_le_jeu(j); r=ok and rpu_present(j); m=ok and mod_present(j); l=[S('Fallout 2 folder:')+' '+(j or '?'),'',('✔  '+S('Fallout 2 is here.')) if ok else '✘  '+S('Fallout 2 is not in this folder. Pick the one with master.dat.')]
    if ok: l+=[('✔  '+S('The Restoration Project is here (with sfall).')) if r else '✘  '+S('The Restoration Project is missing. The mod needs it, and it also brings sfall: use the button below.'),'•  '+(S('A version of the mod is already installed. It will be kept aside, and your saved games are not touched.') if m else S('The mod is not installed yet.'))]
    if LANGUE not in ('fr','en'): l.append('•  '+S("The mod's own texts are in English and in French only."))
    return ok,r,m,'\n'.join(l)
def boucle(j):
    global LANGUE; f=fenetres()
    while True:
        ok,r,m,t=etat(j); l=[]
        if r: l.append(('poser',S('Update the mod') if m else S('Install the mod')))
        if ok and not r: l.append(('rpu',S('Get the Restoration Project...')))
        if m and os.path.isdir(ci(j,'mods',MOD,'hd2d')): l.append(('hd',S('Remove the HD-2D lighting') if hd_pose(j) else S('Add the HD-2D lighting (experimental)')))
        if m: l.append(('oter',S('Remove the mod')))
        if r: l.append(('wine','Wine / Proton : ddraw, sfall...'))
        l+=[('ou',S('Browse...')),('langue','Language : '+dict(LANGUES)[LANGUE]),('fin',S('Close'))]
        try: c=f.choix(TITRE(),t,l)
        except Muet: f=Terminal(); continue
        try:
            if c is None or c=='fin': return 0
            if c=='ou': j=os.path.realpath(f.dossier(j) or '.')
            elif c=='langue': LANGUE=f.choix('Language','',LANGUES) or LANGUE
            elif c=='poser':
                pq=listes_accordees(j); force=False
                if pq:
                    noter('RPU scripts.lst : '+pq); force=f.question(S('Your Restoration Project is not the expected version (2.4.34), and its script lists differ. The game may misbehave badly.\\n\\nInstall anyway?'))
                    if not force: continue
                f.travail(TITRE(),lambda:installer(j,force)); f.message(S("It's installed.\\n\\nStart Fallout 2 as usual. Last Bolt is on the world map, south of the Den. Games already begun work too.\\n\\nTurn on subtitles in the game preferences: the mod's endings have no voice.")); regler_wine(f,j)
            elif c=='hd':
                verifier(j); veut=not hd_pose(j)
                if veut and not f.question(S('HD-2D lighting (experimental): lamps, shadows and glow over the original graphics. In the game, F11 turns it on or off, and Ctrl+F11 the blur.')): continue
                x=hd_regler(j,veut); f.message(x or (S('HD-2D lighting is in place. Your previous display settings are kept, and come back if you remove it.') if veut else S('HD-2D lighting removed: sfall and your display settings are back as they were.')),bool(x))
            elif c=='wine': regler_wine(f,j,True)
            elif c=='oter':
                if f.question(S('Remove the mod? It will be kept in _anciens_mods.\\n\\nAfterwards, load a game saved before you entered a town of the mod.')): f.travail(TITRE(),lambda:enlever(j)); f.message(S('Mod removed. It is kept in {0}',ci(j,ANCIENS)))
            elif c=='rpu':
                mo=RPU_MO+(TRAD_MO if langue_du_jeu(j)!='english' else 0)
                if f.question(S("The Restoration Project (RPU 2.4.34) is made by BGforge. Setup will download {1} MB from its official page:\\n\\n{0}\\n\\nThen, as its Linux guide asks, setup puts the game's file names in lower case, unpacks the archive over the game and runs its own script.\\n\\nPlease note: it requires a clean Fallout 2 and a new game. Saved games made without it will no longer work.\\n\\nContinue?",SITE,mo)): f.travail(TITRE(),lambda:poser_rpu(j)); f.message(S('The Restoration Project is installed. You can now install the mod.'))
        except Arret: f.message(S('Stopped.'))
        except Refus as e: noter(str(e)); f.message(str(e),True)
        except (OSError,zipfile.BadZipFile,zlib.error,struct.error) as e: noter(repr(e)); f.message(str(e),True)
def regler_wine(f,j,demande=False):
    r,deja=surcharge_ici(j)
    if deja:
        if demande: f.message(S('Done: ddraw is set to "native, builtin" in {0}',r))
        return
    if r and f.question(S('Under Wine or Proton, Fallout 2 only loads sfall if ddraw is set to "native, builtin". Without it, neither the Restoration Project nor this mod works.\\n\\nSet it now, for this game only?\\n\\n{0}',r)) and surcharger(j): f.message(S('Done: ddraw is set to "native, builtin" in {0}',r)); return
    f.message(conseil())
def main():
    global LANGUE; j=None; a=sys.argv[1:]
    if '--help' in a or '-h' in a: print('Last Bolt / Dernier Boulon, %s\n  --folder=DIR   Fallout 2 folder\n  --lang=fr      %s\n  --terminal     no windows\n  --silent       no questions: installs the mod, with [--rpu] [--force] [--wine] [--hd2d | --no-hd2d], or [--remove]\n  --log=FILE     default: %s\nExit code: 0 done, 1 refused, 2 error.'%(VERSION,' '.join(k for k,_ in LANGUES),JOURNAL)); return 0
    for z in a:
        if z.startswith('--folder='): j=os.path.realpath(os.path.expanduser(z[9:]))
        elif z.startswith('--lang='): LANGUE=connue(z[7:])
        elif z.startswith('--log='): globals()['JOURNAL']=os.path.abspath(z[6:])
        elif z not in ('--terminal','--silent','--remove','--force','--wine','--rpu','--hd2d','--no-hd2d'): print('? '+z+' (--help)'); return 2
    if j is None: j=chercher()
    if '--silent' in a:
        AVANCE[0]=lambda p,m:m and print(m)
        try:
            if '--rpu' in a and '--remove' not in a and not rpu_present(j): poser_rpu(j)
            enlever(j) if '--remove' in a else installer(j,'--force' in a,True if '--hd2d' in a else False if '--no-hd2d' in a else None)
            if '--wine' in a and '--remove' not in a and not surcharger(j): print(conseil())
            return 0
        except Refus as e: noter(str(e)); print(e,file=sys.stderr); return 1
        except Exception as e: noter(repr(e)); print(repr(e),file=sys.stderr); return 2
    try: return boucle(j)
    except (KeyboardInterrupt,EOFError): print(); return 1
if __name__=='__main__': sys.exit(main())
