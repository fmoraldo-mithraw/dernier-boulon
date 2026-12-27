import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# L'abri 47-B dans une partie deja commencee : l'ascenseur, le nouveau niveau 6, l'arrivee au 8. Une copie d'une vraie sauvegarde (la plus recente, ou SLOT=nn), avec les fichiers du dossier data du jeu par-dessus le mod, comme chez Fabien. Le jeu installe n'est que lu.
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
def bye(): leave(); close(); OPEN[0]=0
def at(): n=len(log()); cmd('where',wait=1); m=re.findall(r'map (\d+) elev (\d) tile (\d+)',log()[n:]); return tuple(int(z) for z in m[-1]) if m else (0,0,0)
def seen(w,n): return w in log()[n:]
def up(x,y,e): cmd('tele %d %d'%(h(x,y),e),wait=1.5)
def team(t,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
def wipe(t,e=0):
    for _ in range(4):
        l=team(t,e)
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)      # le combat se clot quand on passe son tour ; sinon les minuteries dorment
    key('Return'); time.sleep(1)
S=33554432
# en plein combat, ni conversation ni terminal : passer son tour, puis recommencer
_usex,_meet=usex,meet
def again(f,*a,**k):
    for t in range(5):
        n=len(log()); f(*a,**k)
        if '[REPLY]' in log()[n:] or '[MSG]' in log()[n:] and 'pas utilisable' not in log()[n:] and f is _usex and a[3] in (33554432+161,33554432+421): return
        cmd('endcombat','heal'); time.sleep(1)
def usex(*a,**k): again(_usex,*a,**k)
def meet(*a,**k):
    n=len(log()); _meet(*a,**k); attend(n,15)
def lift(x,y,e,text,wait=5):      # l'ascenseur : on clique, on choisit
    usex(x,y,e,S+1293); shot('l%d%d'%(x,e)); r=pick(text); time.sleep(wait); OPEN[0]=0; return r
F3=194
def attend(n,sec=40):      # il parle de lui-meme : on attend qu'il ouvre la bouche
    for _ in range(sec):
        if '[REPLY]' in log()[n:]: time.sleep(1); OPEN[0]=1; show(); return True
        time.sleep(1)
    return False
cmd('proto 16777295 36') if False else None
print('=== du 5 au 6'); cmd('sets bofondb_ 1','heal'); go(188,77,75,1); shot('a0'); wipe(241,1); wipe(242,1); wipe(246,1); usex(77,72,1,S+1293); shot('a1'); check(pick('Niveau 6'),'le bouton du 6'); time.sleep(6); OPEN[0]=0; p=at(); print(p); check(p[0]==F3,'le nouveau niveau 6'); shot('a2')
cmd('heal'); n=len(log()); up(106,99,0); print('parle',attend(n,20)); shot('a3'); bye(); wipe(241,0)
print('=== l ancien niveau 6 reste praticable'); go(188,82,126,2); shot('b0'); wipe(241,2); usex(81,124,2,S+1293); shot('b1'); check(OPEN[0]==1,'sa cabine repond'); print(options()); check(pick('Niveau 6'),'elle mene au nouveau'); time.sleep(6); OPEN[0]=0; check(at()[0]==F3,'on y est')
print('=== du 7 au 8'); cmd('sets bofondd_ 1','heal'); go(189,77,75,0); wipe(241,0); wipe(240,0); usex(77,72,0,S+1293); check(pick('Niveau 8'),'le bouton du 8'); time.sleep(6); OPEN[0]=0; p=at(); print(p,199-p[2]%200,p[2]//200); check(p[1]==1 and abs(199-p[2]%200-93)<3,'devant la porte'); shot('c0'); up(120,122,1); shot('c1')
print('=== les archives'); go(188,136,83,1); wipe(241,1); shot('d0'); usex(140,79,1,S+806); print(log()[-300:]); usex(141,80,1,S+805); shot('d1'); bye()
print('ECHECS',FAIL)
