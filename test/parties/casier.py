import re
import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Le casier a tete de mort du collecteur : le code de Tessa, et ce qui arrive dans le sac ; les vannes, la turbine et le rayonnage. Une copie d'une vraie sauvegarde (la plus recente, ou SLOT=nn), avec les fichiers du dossier data du jeu par-dessus le mod, comme chez Fabien. Le jeu installe n'est que lu.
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
maps=open(B+'/data/data/maps.txt',encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1)); CO=num('collec')
def bag(): return dict((int(p),int(n)) for p,n in re.findall(r'\((\d+)\) x(\d+)',cmd('inv',wait=.6).split('[T] inv:')[-1]))
print(cmd('gets botessav'),cmd('gets bocascol')); cmd('sets botessav 1','sets bocascol 0','sets bocodtes 1'); before=bag(); go(CO,72,76,1); time.sleep(2); cmd('killrats') if False else None; shot('ca_0')
for y in (72,73):
    n=len(log()); cmd('tele %d 1'%h(71,y+2)); cmd('use %d 1 188'%h(70,y),wait=2.5); t=log()[n:]; print(t[-500:])
    if '[REPLY]' in t: break
check('[REPLY]' in t,'le casier parle'); OPEN[0]=1; show(); shot('ca_1'); check(pick('code de Tessa'),'le code'); shot('ca_2'); pick('Ouvrir la porte'); OPEN[0]=0; time.sleep(1); n=len(log()); cmd('use %d 1 188'%h(70,72),wait=3); shot('ca_ouvert'); key('a'); time.sleep(1); shot('ca_pris'); key('Escape'); time.sleep(1); after=bag(); new={p:after[p]-before.get(p,0) for p in after if after[p]>before.get(p,0)}; print('recu',new); check(len(new)>=3,'le contenu arrive dans le sac'); shot('ca_3')
for x in (73,76):
    n=len(log()); cmd('tele %d 1'%h(x+1,75)); cmd('use %d 1 188'%h(x,72),wait=2.5); print(x,log()[n:][-260:]); shot('ca_%d'%x); key('Escape')
go(CO,96,106,1); time.sleep(1); shot('ca_turbine'); go(CO,74,90,1); time.sleep(1); shot('ca_bleue'); go(CO,96,117,1); time.sleep(1); shot('ca_jaune'); go(CO,107,78,1); time.sleep(1); shot('ca_rayon')
print('ECHECS',FAIL)
