# La cellule du sherif dans une vraie partie ou l'affaire est close (SLOT=41) : le vagabond n'y est plus, et il n'y en a pas deux.
import re,os; os.environ['SLOT']='41'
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
def gens(): return folk(0)
go(num('depot2'),76,130,0); time.sleep(2); z=[q for q in gens() if 'Novak' in q[0]]; print(z); check(not [q for q in z if not q[4]],'la cellule est vide'); shot('pr_cellule'); print(cmd('gets bofusil_')[-50:])
cmd('sets bofusil_ 2'); go(num('depot1'),101,150,0); go(num('depot2'),76,130,0); time.sleep(2); z=[q for q in gens() if 'Novak' in q[0]]; print(z); check(len([q for q in z if not q[4]])==1,'il est la, une seule fois, tant que l affaire est ouverte'); shot('pr_avant')
cmd('sets bofusil_ 3'); time.sleep(3); z=[q for q in gens() if 'Novak' in q[0]]; print(z); check(not [q for q in z if not q[4]],'il part tout de suite'); print('ECHECS',FAIL)
