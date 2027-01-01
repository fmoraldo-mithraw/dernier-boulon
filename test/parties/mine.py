import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Les eboulis des Deux-Freres dans une partie deja commencee (SLOT=47) : les anciens tas muets sont remplaces, et n'importe quelle pierre repond.
# Une copie d'une vraie sauvegarde (la plus recente, ou SLOT=nn), avec les fichiers du dossier data du jeu par-dessus le mod, comme chez Fabien. Le jeu installe n'est que lu.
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

import re
PIERRES=[tuple(int(z) for z in v.split(',')) for v in os.environ.get('PIERRES','').split()]          # x,y,numero de chaque pierre du bon eboulis, d'apres ./build.sh releve FRERES2
maps=open(B+'/data/data/maps.txt',encoding='latin1').read(); FR=int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*freres2?\b',maps).group(1))
def use(x,y,pid): n=len(log()); cmd('use %d %d %d'%(h(x,y),1,33554432+pid),wait=1); return log()[n:]
cmd('sets boeboula 0','sets bosonner 1','hours 1',wait=1); go(FR,108,94,1); time.sleep(3); shot('m0')
check('nothing' in use(100,90,281) and 'nothing' in use(98,92,281),'les anciens tas sont partis')
for x,y,p in PIERRES: n=len(log()); cmd('look %d 1 %d'%(h(x,y),33554432+p),wait=.5); check('nothing' not in log()[n:],'une pierre en %d,%d'%(x,y))
x,y,p=PIERRES[0]; use(x,y,p); time.sleep(4); n=len(log()); cmd('gets boeboula',wait=.5); check('boeboula = 1' in log()[n:],'le passage est ouvert'); shot('m1')
for x,y,p in PIERRES[1:]: check('nothing' in use(x,y,p),'la pierre %d,%d est partie'%(x,y))
print('ECHECS',FAIL)
