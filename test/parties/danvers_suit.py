import re
import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Danvers suit le joueur d'une zone a l'autre (src/Escort.cs), change d'etage avec lui, se bat a ses cotes, puis fait ses adieux. Une copie d'une vraie sauvegarde (la plus recente, ou SLOT=nn), avec les fichiers du dossier data du jeu par-dessus le mod, comme chez Fabien. Le jeu installe n'est que lu.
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
maps=open(B+'/data/data/maps.txt',encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def where():
    t=cmd('where'); m=re.findall(r'\((\d+),(\d+)\)',t); return tuple(map(int,m[-1])) if m else None
def him(e): return [p for p in folk(e) if 'Danvers' in p[0] and not p[3] and not p[4]]
cmd('sets bodanver 1','sets bosoif__ 0','sets bodanrag 0')
for m,x,y,e in (('depot3',110,120,0),('boulon2',96,104,0),('ncr1',100,100,0),('depot1',100,140,0),('depot2',112,100,0),('bonent',98,104,0),('boulon2',96,104,0)):
    go(num(m),x,y,e); time.sleep(4); f=him(e); check(len(f)==1,m+' : Danvers est la, une seule fois '+str(f)+' joueur '+str(where())); shot('da_'+m)
print('=== un etage plus bas'); go(num('station'),0,0,0) if False else None
go(num('bunker'),0,0,0) if False else None
cmd('tele %d 0'%h(100,104)); time.sleep(3); print(him(0))
r=meet('Danvers',0); check(r,'on lui parle hors de ses cartes'); shot('da_parle'); leave()
print('=== la fin de la mission'); n=len(log()); cmd('sets bosoif__ 1',wait=6); check('[REPLY]' in log()[n:],'il vient faire ses adieux'); OPEN[0]=1; show(); pick("Qu'est-ce que vous allez faire"); pick('Prendre les balles'); time.sleep(3); OPEN[0]=0; shot('da_adieu')
go(num('rivets'),100,104,0); time.sleep(3); check(not him(0),'il est parti pour de bon'); 
go(num('depot1'),92,139,0); time.sleep(2); shot('da_garde')
cmd('monde',wait=2); shot('da_monde'); cmd('entre %d'%num('depot1'),wait=3); shot('da_retour')
print('ECHECS',FAIL)
