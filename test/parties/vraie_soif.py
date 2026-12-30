import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# La Soif dans une vraie partie : une copie de la sauvegarde la plus recente (la plus recente, ou SLOT=nn), avec les fichiers du dossier data du jeu par-dessus le mod, comme chez Fabien. Le jeu installe n'est que lu.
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
maps=open(B+'/data/data/maps.txt',encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
def there(m,x,y,name,s,e=0):
    go(m,x,y,e); time.sleep(2); shot(s); f=[p for p in folk(e) if name in p[0]]; check(any(not p[3] and not p[4] for p in f),name+' est la')
def parle(name,e=0): check(meet(name,e),'parler a '+name); leave()
time.sleep(3); there(number('ncr2'),139,90,'Tibbets','s_tibbets'); meet('Tibbets',0); check(pick('Du travail'),'il donne du travail'); leave()
there(number('depot1'),94,137,'Walt','s_porte'); parle('Walt'); there(number('depot2'),80,91,'Darkwater','s_place'); parle('Darkwater'); there(number('depot3'),99,100,'Marjorie','s_hotel')
there(number('depot2'),112,145,'Ruth Maddox','s_maddox'); meet('Ruth Maddox',0); pick('Quel genre'); check(pick("D'accord"),'la mission'); leave()
there(number('campkh'),66,110,'Tolui','s_camp'); cmd('sets bocampba 1','sets bocamptu 2'); go(number('depot1'),94,132,0); time.sleep(3); shot('s_alerte'); OPEN[0]=1; leave(); t=cmd('gets boalertd'); check('= 1' in t,'Briggs a donne l alerte')
there(number('pompe'),103,112,'Khan','s_station'); cmd('sets bostatkh 1','hours 1'); time.sleep(3); t=cmd('gets bosoif__'); check('= 1' in t,'l eau est perdue')
there(number('depot2'),112,84,'Harlan','s_foule'); go(number('collec'),70,121,0); time.sleep(2); shot('s_collecteur')
t=log(); check(not re.search(r'script.{0,30}(error|abort)|out of bounds',t,re.I),'aucune erreur de script')
print('ECHECS',FAIL)
