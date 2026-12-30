import re
import sys,os,shutil,subprocess,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Le sherif de Depotville et ses trois affaires (src/Sheriff.cs), la porte de l'hopital, Ott derriere son bureau, les objets recales contre leur mur. Une copie d'une vraie sauvegarde (la plus recente, ou SLOT=nn), avec les fichiers du dossier data du jeu par-dessus le mod, comme chez Fabien. Le jeu installe n'est que lu.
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
D1,D2,D3=num('depot1'),num('depot2'),num('depot3')
def sv(n,v): cmd('sets %s 0'%'bo_zz'); t=cmd('gets %s'%n); check(re.search(r'%s\D+%d\b'%(n,v),t) is not None,n+' = %d (%s)'%(v,t.strip()[-40:]))
def P(t): check(pick(t),t[:50])
def bye(): leave(); close(); OPEN[0]=0
cmd('caps 2000','sk 14 200','sk 13 150','sk 17 150','sk 12 150','sk 15 150') if False else None
[cmd('sk %d 180'%k) for k in (10,12,13,14,15,17)]; cmd('give 41 2000')
go(D1,92,82,0); time.sleep(2); shot('sh_hopital')
go(D2,72,150,0); time.sleep(2); w=[p for p in folk(0) if 'Lars' in p[0] or 'Novak' in p[0] or 'Ott' in p[0]]; print(w); check(len([p for p in w if 'Lars' in p[0]])==1,'un seul sherif'); cmd('tele %d 0'%h(73,144)); time.sleep(1); shot('sh_bureau')
print('=== le fusil'); meet('Lars',0); shot('sh_lars'); P('du travail pour quelqu'); P('dans votre cellule'); P('Et les autres affaires'); P('dangereux'); P('Et les autres affaires'); P('La plus urgente'); P('ne paie-t-il pas'); bye(); sv('bofusil_',1); sv('boterri_',1); sv('boadler_',1)
meet('Novak',0); shot('sh_novak'); P('rien entendu'); P('Non, en effet'); bye(); sv('bofuscle',1)
go(D3,122,134,0); meet('Rose',0); P('vous a volé le fusil'); P('[Regarder le mur.]'); P('[Se retourner'); P('Il avait la clé'); shot('sh_rose'); P('A qui'); P('voir Corrigan'); OPEN[0]=0; sv('bofusil_',2)
go(D2,116,101,0); meet('Corrigan',0); P('un fusil en gage'); shot('sh_corri'); P('Voilà six cents'); bye(); sv('bofuspri',1); time.sleep(1); print(cmd('inv')[-400:])
go(D3,122,134,0); meet('Rose',0); P('[Lui rendre le fusil.]'); bye(); sv('bofuspri',2)
go(D2,73,144,0); meet('Lars',0); P('a retrouvé son fusil'); bye(); sv('bofusil_',4); 
print('=== Adler'); go(D3,137,100,0); time.sleep(2); shot('sh_adler0'); cmd('tele %d 0'%h(140,97)); time.sleep(1); shot('sh_adler'); meet('Adler',0); P('ces onze dollars'); bye()
go(D1,98,72,0); meet('Abbott',0); P('Madame Adler'); bye(); sv('boadlall',1)
cmd('sets bofoule_ 1'); go(D2,137,121,0); time.sleep(1); shot('sh_ott'); meet('Ott',0); P('au nom d'); P('La docteure Abbott dit'); bye(); sv('boadlpap',1); cmd('tele %d 0'%h(124,121)); time.sleep(1); shot('sh_enseigne')
go(D3,140,97,0); meet('Adler',0); P('facture barrée'); bye(); sv('boadler_',3)
go(D2,73,144,0); meet('Lars',0); P('réglé, chez Adler'); bye(); sv('boadlpay',1)
print('=== le terrier'); go(D1,76,117,0); time.sleep(2); shot('sh_trou'); usex(73,114,0,33554432+111); show(); P("[S'allonger"); P('[Se relever'); shot('sh_trou2'); P('Frapper sur la'); P('[Frapper encore'); OPEN[0]=0; time.sleep(3); shot('sh_betes'); B=[p for p in folk(0) if re.search('aupe|ochon|[Rr]at',p[0]) and not p[3]]; print(B); check(len(B)==4,'quatre betes sortent')
for p in B: cmd('kill %d 0'%h(p[1],p[2]))
time.sleep(2); cmd('endcombat'); time.sleep(1); sv('boterri_',4)
go(D2,73,144,0); meet('Lars',0); P('Plus rien ne creuse'); shot('sh_fin'); bye(); check(not [p for p in folk(0) if 'Novak' in p[0] and not p[4]],'la cellule est vide')
for m,e,x,y,n in ((num('collec'),0,94,80,'col0'),(num('collec'),0,110,80,'col0b'),(num('collec'),1,96,108,'turbine'),(num('collec'),1,112,118,'col1b')): go(m,x,y,e); time.sleep(1); shot('sh_'+n)
print('ECHECS',FAIL)
