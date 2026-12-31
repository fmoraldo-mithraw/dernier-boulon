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
n=len(log()); va('depot3',117,132); check(len(la('Ezra'))==1,'Ezra est chez Rose '+str(la('Ezra'))); k=len(log()); cmd('look %d 0 %d'%(h(116,124),33554432+494),wait=1); print([l for l in log()[k:].split('\n') if 'MSG' in l]); check('tabli' in log()[k:],"l'etabli dit son nom"); shot('dj_ezra')
cmd('tele %d 0'%h(119,128),wait=1.5); shot('dj_etabli'); cmd('tele %d 0'%h(103,96),wait=1.5); shot('dj_tapis')
va('depot2',74,142); shot('dj_sherif'); va('depot3',149,119)
cmd('tele %d 0'%h(149,119),wait=1); shot('dj_sortie3');
check(len(la('Stubbs'))==1,'le garde est devant le magasin '+str(la('Stubbs'))); check(not [p for p in folk(0) if (p[1],p[2]) in ((104,132),(106,133))],'la reserve est vide'); cmd('tele %d 0'%h(116,144),wait=1.5); shot('dj_garde')
va('depot2',82,115); check(len(la('Gil Moretti'))==1,'Gil est devant le palais '+str(la('Gil Moretti'))); shot('dj_gil'); m=la('Maddox'); print('Maddox',m)
if m: cmd('tele %d 0'%h(m[0][1]+4,m[0][2]-1),wait=1.5); shot('dj_maddox')
cmd('tele %d 0'%h(138,140),wait=1.5); shot('dj_sortie2')
va('campkh',101,99); check(len(la('Erdem'))==1,'Erdem est au camp '+str(la('Erdem'))); shot('dj_erdem')
va('depot1',148,86); shot('dj_sortie1'); cmd('tele %d 0'%h(92,136),wait=2); shot('dj_porte'); L=[(p[0],p[1],p[2]) for p in folk(0) if 130<p[2]<145]; print(L); check(not [p for p in L if p[2] in (139,141)],'les soldats sont en ligne'); va('carrie3',62,110); cmd('tele %d 0'%h(98,102),wait=2); shot('dj_carriere')
cmd('sets boamierd 3'); va('depot3',100,125); va('depot1',94,84); check(len(la('Holm'))==1,'Holm attend '+str(la('Holm'))); shot('dj_holm')
va('pompe',104,97); shot('dj_trappe'); k=len(log()); cmd('at %d 0'%h(100,87),wait=.6); print(log()[k:][-160:])
va('depot3',149,119); cmd('tele %d 0'%h(155,120),wait=3); shot('dj_carte')
print([l[:160] for l in log()[n:].split('\n') if 'BOITE' in l or 'rror' in l][:6]); print('ECHECS',FAIL)
