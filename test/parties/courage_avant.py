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
AI=B+'/data/data/ai.txt'
if 'avant' in os.path.basename(sys.argv[0]):   # l'ancien reglage du jeu, pour comparer
    a=open(AI,encoding='latin-1',newline='').read(); k=a.index('[BOULON PILLARD]'); open(AI,'w',encoding='latin-1',newline='').write(a[:k]+a[k:].replace('min_to_hit=-300','min_to_hit=20').replace('run_away_mode=never','run_away_mode=tourniquet').replace('hurt_too_much=blind','hurt_too_much=crippled, blind'))
subprocess.run(['python3',R+'/tools/mkdat.py',B+'/data',B+'/patch000.dat','proto'],check=True)
S=max([q for q in glob.glob(D+'/SAVEGAME/SLOT*/SAVE.DAT') if not glob.glob(os.path.dirname(q)+'/*.BAK')],key=os.path.getmtime) if 'SLOT' not in os.environ else D+'/SAVEGAME/SLOT'+os.environ['SLOT']+'/SAVE.DAT'
print('sauvegarde',S); shutil.copytree(os.path.dirname(S),B+'/data/SAVEGAME/SLOT01',dirs_exist_ok=True)
T=B+'/data/SAVEGAME/SLOT01/PEAGE.SAV'
if os.path.exists(T): subprocess.run(['python3',R+'/tools/toit_peage.py',T,T])
new(); n=len(log()); cmd('load 1',wait=4); key('Return'); time.sleep(12); cmd('where','hp',wait=1); print(log()[n:][-600:]); shot('v0'); check('load rc 1' in log()[n:] and 'lvl 1\n' not in log()[n:],'la sauvegarde se charge')
# Dans une vraie partie : les douze de la Kermesse se battent contre le joueur. Le moteur d'essai ecrit une ligne FLEEING chaque fois que quelqu'un decide de fuir.
from collections import Counter
def fight(name,m,x,y,e,var,turns):
    go(m,x,y,e); n=len(log()); cmd('setm %d 1'%var); time.sleep(6); shot(name+'0')
    for i in range(turns): cmd('heal',wait=.2); key('space',wait=12)
    shot(name+'1'); t=log()[n:]; c=Counter(l.split('[T] ')[1] for l in t.split('\n') if 'FLEEING' in l); print('==',name,'combat','see' in t or 1,'fuites',sum(c.values())); [print('    ',v,k) for k,v in c.most_common(12)]; cmd('hp'); cmd('who %d'%e,wait=1)
    print('   ',[(p[0],p[1],p[2],'mort' if p[3] else '') for p in folk(e)][:30]); return sum(v for k,v in c.items() if any(w in k for w in ('Impr','Gard','Palad','Recr','Prud','Forain','rit','Loyal','Pillard')))
a=fight('kermesse',190,90,113,0,6,3)
print('fuites des ennemis :',a)
if 'avant' not in os.path.basename(sys.argv[0]): check(a==0,'personne ne fuit')
print('ECHECS',FAIL)
