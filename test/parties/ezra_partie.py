import re
import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Une partie deja commencee recoit tout ce qui est nouveau (Ezra et son etabli, Gil, Erdem, Holm, les sorties, les tourelles, Maddox en Ranger). Danvers suit le joueur d'une zone a l'autre (src/Escort.cs), change d'etage avec lui, se bat a ses cotes, puis fait ses adieux. Une copie d'une vraie sauvegarde (la plus recente, ou SLOT=nn), avec les fichiers du dossier data du jeu par-dessus le mod, comme chez Fabien. Le jeu installe n'est que lu.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); G=open(R+'/work/installe/jeu.txt').read().strip(); B=R+'/test/bench'; D=G+'/data'
for r,ds,fs in os.walk(D):
    rel=os.path.relpath(r,D)
    if rel.lower().split('/')[0] in('savegame','maps'): ds[:]=[]; continue
    # le son ne change rien ici, et CE plante avec les scripts globaux de sfall (test/bench.sh les ecarte deja)
    if rel.lower().split('/')[0] in('sound','scripts'): continue
    for f in fs:
        if f.lower()=='worldmap.dat': continue
        q=B+'/data/'+rel.lower()+'/'; os.makedirs(q,exist_ok=True); t=q+f.lower(); os.path.exists(t) and os.chmod(t,0o644); shutil.copyfile(r+'/'+f,t)
S=max([q for q in glob.glob(D+'/SAVEGAME/SLOT*/SAVE.DAT') if not glob.glob(os.path.dirname(q)+'/*.BAK')],key=os.path.getmtime) if 'SLOT' not in os.environ else D+'/SAVEGAME/SLOT'+os.environ['SLOT']+'/SAVE.DAT'
# le vrai jeu relit d'abord les fiches de compagnons gardees dans la sauvegarde ; le moteur du banc non : on les met par-dessus
import gzip
for f in glob.glob(os.path.dirname(S)+'/proto/*/*.pro')+glob.glob(os.path.dirname(S)+'/proto/*/*.PRO'):
    b=open(f,'rb').read(); b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b; q=B+'/data/proto/'+f.split('/')[-2].lower()+'/'; os.makedirs(q,exist_ok=True); t=q+f.split('/')[-1].lower(); os.path.exists(t) and os.chmod(t,0o644); open(t,'wb').write(b)
subprocess.run(['python3',R+'/tools/mkdat.py',B+'/data',B+'/patch000.dat','proto'],check=True)
print('sauvegarde',S); shutil.copytree(os.path.dirname(S),B+'/data/SAVEGAME/SLOT01',dirs_exist_ok=True)
T=B+'/data/SAVEGAME/SLOT01/PEAGE.SAV'
if os.path.exists(T): subprocess.run(['python3',R+'/tools/toit_peage.py',T,T])
new(); n=len(log()); cmd('load 1',wait=4); key('Return'); time.sleep(12); cmd('where','hp',wait=1); print(log()[n:][-600:]); shot('v0'); check('load rc 1' in log()[n:] and 'lvl 1\n' not in log()[n:],'la sauvegarde se charge')
if FAIL: print('\n'.join(l[:260] for l in log().split('\n') if l.startswith('#') or 'SIG' in l or 'script' in l.lower() or 'rror' in l)[-6000:]); print('ECHECS',FAIL); sys.exit()
maps=open(B+'/data/data/maps.txt',encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def where():
    t=cmd('where'); m=re.findall(r'\((\d+),(\d+)\)',t); return tuple(map(int,m[-1])) if m else None
def him(e): return [p for p in folk(e) if 'Danvers' in p[0] and not p[3] and not p[4]]
def sur(x,y,e,pid): 
    n=len(log()); cmd('at %d %d'%(h(x,y),e),wait=.6); return log()[n:]
def la(nom,e=0): return [p for p in folk(e) if nom in p[0] and not p[3] and not p[4]]
def va(m,x,y): go(num(m),x,y,0); time.sleep(3); cmd('endcombat'); time.sleep(.5)
# Ezra Pell dans une partie commencee : il fabrique une boite de chaque page, contre de l'argent.
def dit(t): check(pick(t),'reponse : '+t[:50])
def sac(p):
    n=len(log()); cmd('inv',wait=.8); return sum(int(q) for a,q in re.findall(r'\((\d+)\) x(\d+)',log()[n:]) if int(a)==p)
va('depot3',117,131); cmd('give 41 5000'); P=(29,34,95,38); a=[sac(p) for p in P]+[sac(41)]; shot('ez_etabli'); meet('Pell',0); shot('ez_parle')
for page,mun in (('arme de poing','10 mm à charge creuse'),('fusil et de mitrailleuse','.223 blindé'),('Des cartouches','calibre 12'),('Des cellules','Petite cellule')): dit(page); shot('ez_'+page[-6:].strip()); dit(mun); dit('Rien de tout')
dit('Je n'); leave(); b=[sac(p) for p in P]+[sac(41)]; print('--- avant',a,'| apres',b); check([y-x for x,y in zip(a[:4],b[:4])]==[1]*4 and a[4]-b[4]==110+300+330+600,"quatre boites de plus, et de l'argent en moins"); print('ECHECS',FAIL)
