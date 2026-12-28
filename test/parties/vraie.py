import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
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
def there(m,x,y,name,s,e=0):
    go(m,x,y,e); shot(s); f=[p for p in folk(e) if name in p[0]]; print('  ',name,f); check(any(not p[3] and not p[4] for p in f),name+' est la')
def thing(x,y,pid,what,e=0): n=len(log()); cmd('use %d %d %d'%(h(x,y),e,33554432+pid),wait=.6); check('nothing' not in log()[n:],what)
go(178,98,72,0); shot('p0'); go(175,127,89,0); shot('k1'); go(178,84,112,0); shot('p1'); thing(79,108,896,'le poteau du Peage'); thing(79,110,897,'la corde de Fulbert'); thing(85,98,653,'la barriere'); thing(93,95,597,'la guerite'); close()
go(179,123,114,0); shot('b1'); cmd('who 0',wait=1); print([q for q in folk(0) if 108<=q[1]<=126 and 108<=q[2]<=124]); there(178,92,108,'Sidonie','v1'); meet('Sidonie',0); shot('v1b'); leave()
go(176,98,103,0); shot('v2')
there(186,112,92,'Blandine','v3'); meet('Blandine',0); shot('v3b'); leave()
there(173,74,110,'Ferdinand','v4')
there(180,88,98,'Gédéon','v5')
go(179,96,104,0); shot('v6'); go(177,62,106,0); shot('v7'); go(174,100,100,1); shot('v8'); go(188,133,84,1); shot('v9'); cmd('who 1',wait=1); check(any('Classeur' in p[0] for p in folk(1)),'Classeur est la')
for k,(m,x,y,e) in enumerate(((173,96,104,0),(175,92,104,0),(182,98,104,0),(182,100,98,1),(182,100,98,2),(184,92,104,0),(174,100,100,2),(174,100,92,0))): go(m,x,y,e); shot('w%d'%k)
print('ECHECS',FAIL)

# bo_sauve : les etapes et les reputations calculees sur une vraie partie
for g in (13,15,16,19,60,147,148,199,298,392,394,704,736,746): cmd('gvar %d'%g,wait=.2)
key('p',wait=2); cmd('click 380 507',wait=1); cmd('click 640 290',wait=1); shot('pb'); key('Escape',wait=1); key('c',wait=2); cmd('click 485 500',wait=1); shot('ka'); key('Escape',wait=1)
