import re
import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# L'enseigne du Bureau des eaux, vue par le moteur. Une copie d'une vraie sauvegarde (la plus recente, ou SLOT=nn), avec les fichiers du dossier data du jeu par-dessus le mod, comme chez Fabien. Le jeu installe n'est que lu.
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
maps=open(B+'/data/data/maps.txt',encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1)); D2,CO=num('depot2'),num('collec')
go(D2,124,120,0); time.sleep(2); shot('eb_0')
go(num('depot1'),75,117,0); time.sleep(1.5); shot('eb_trou'); go(CO,70,121,0); time.sleep(2); shot('eb_g0'); print('betes',len([p for p in folk(0) if not p[3] and not p[4]]))
for k,(x,y) in enumerate(((84,110),(116,110),(128,98),(128,88),(100,78),(70,78),(70,95),(90,121))): cmd('tele %d 0'%h(x,y)); time.sleep(1.2); shot('eb_g%d'%(k+1)); cmd('endcombat')
go(CO,96,108,1); time.sleep(1.5); shot('eb_turb'); n=len(log())
for x,y,e,p in ((94,116,0,1172),(88,115,0,1171),(72,86,1,1019),(106,88,2,835)): cmd('tele %d %d'%(h(x-2,y+2),e)); cmd('nomme %d %d %d'%(h(x,y),e,33554432+p),wait=.8)
print(log()[n:][-1500:]); print('ECHECS',FAIL)
