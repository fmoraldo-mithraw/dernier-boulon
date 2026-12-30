# La Soif, acte 2 (mode 2). MODE=1 : par la force (carriere d'assaut avec les prisonniers, Temur tue, convoi defendu) ; 2 : par la parole (Crane paye, Temur juge, roue reparee) ; 3 : par l'ombre (galerie, fente de nuit, carnet vole, carte de Temur) puis la source prise... annulee.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE=int(os.environ.get('MODE') or re.search(r'soif2_?(\d)?',sys.argv[0]).group(1) or 1)
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,CA,SO,GR,GU,DH=[number(n) for n in ('depot1','depot2','carrie2','source','grotte','gue','dehors')]; N=f'q{MODE}_'
def P(t): check(pick(t),'reponse : '+t[:50])
def seen(name,e=0): return any(name in q[0] and not q[3] and not q[4] for q in folk(e))
def sfall(name,n):
    k=len(log()); cmd('gets '+name); m=re.findall(name+r' = (-?\d+)',log()[k:]); check(bool(m) and int(m[-1])==n,f'{name} = {m[-1] if m else "?"} (attendu {n})')
def at(x,y,e,n): cmd(f'tele {h(x,y)} {e}',wait=1.3); shot(N+n)
def ou():
    k=len(log()); cmd('where'); m=re.findall(r'map (\d+) elev (\d)',log()[k:]); return (int(m[-1][0]),int(m[-1][1])) if m else None
def purge(rx,e):
    for _ in range(6):
        l=[q for q in folk(e) if not q[3] and not q[4] and re.search(rx,q[0])]
        if not l: break
        for q in l: cmd(f'kill {h(q[1],q[2])} {e}',wait=.15)
    cmd('endcombat','heal'); cmd('hours 1'); time.sleep(2)
def fente(): usex(92,89,0,S+1019,wait=4); check(ou()==(GR,0),f'la fente, derriere l\'eau : {ou()}'); OPEN[0]=0
def passe(x,y,e,vers): usex(x,y,e,S+(139 if vers[2] else 584),wait=4); check(ou()==vers[:2],f'passage {x},{y} -> {vers[:2]} : {ou()}'); OPEN[0]=0
BETES=r'Rat |ecko|corpion|cochon|taupe|ecko|riffemort|Fourmi'
new(); cmd('give 41 3000','give 40 6','give 51 2','stat 4 8','stat 1 8','stat 0 8','xp 45000'); [cmd(f'sk {k} 230') for k in (3,7,8,9,10,11,12,13,14,15)]
cmd('sets bomiskha 1','sets bocampba 1','sets bocamptu 2','sets boalertd 1','sets bostatkh 1','sets bosoif__ 2','sets boeaudep 1','sets bofoule_ 1','sets bofilcla 1','sets bofutvu_ 1','sets boindcar 1',*(['sets bosabord 1'] if MODE==1 else ['sets boorhsai 2'] if MODE==2 else []))
go(D2,81,90,0); meet('lène Darkwater',0); shot(N+'maire'); P("pas d'autre eau"); P("Et l'Abri 13"); P("Il reste donc"); leave(); meet('Samuel Ott',0); shot(N+'ott'); P("De l'eau claire"); P('Où faut-il chercher'); P('Deux points suffisent'); leave(); gv(253,1)
# la carriere
go(CA,60,110,0); time.sleep(1); at(70,108,0,'carriere'); at(103,106,0,'front')
if MODE==1:
    meet('Nell',0); shot(N+'nell'); P('Et si vous arr'); P('dynamite'); shot(N+'signal'); leave(); time.sleep(6); shot(N+'revolte'); purge(r'Crane|Garde',0); sfall('bocarrba',3); shot(N+'apres')
    meet('Nell',0); P('Dépôtville a soif'); shot(N+'nell2'); leave(); sfall('boevades',1); usex(108,112,0,S+3); P('Le lire'); leave(); passe(123,111,0,(CA,1,0)); purge(BETES,1)
if MODE==2:
    k_=len(log()); cmd(f'tele {h(102,119)} 0',wait=3.5); shot(N+'crane'); OPEN.__setitem__(0,1) if '[REPLY]' in log()[k_:] else meet('Silas',0); P('Je cherche de l'); P('Voilà mille'); leave(); sfall('bocarrba',1); usex(108,112,0,S+3); P('Le lire'); shot(N+'registre'); leave(); passe(123,111,0,(CA,1,0)); purge(BETES,1)
if MODE==3: passe(70,125,0,(CA,1,0)); print('  betes',[(q[0],q[1],q[2]) for q in folk(1)]); shot(N+'galerie'); purge(BETES,1)
usex(104,85,1,S+1019); shot(N+'mur'); P('Comparer'); shot(N+'mur2'); leave(); sfall('boptcarr',1); passe(139,96,1,(CA,0,1))
# la Source et sa grotte
go(SO,64,112,0); time.sleep(1); at(98,108,0,'source')
if MODE<3:
    meet('Sarna',0); shot(N+'sarnai'); P('Un des vôtres'); P('la lettre' if MODE==1 else 'mains d\'Orhan'); shot(N+'preuve'); P('deux cents ans'); leave(); sfall('bosarnai',2); at(110,92,0,'fente'); fente()
else:
    m=re.findall(r'hour (\d+)',cmd('hour',wait=.3)); cmd('hours %d'%((23-(int(m[-1])//100 if m else 12))%24),wait=.5); at(110,92,0,'fente'); fente()
shot(N+'grotte'); print('  betes',[(q[0],q[1],q[2]) for q in folk(0)]); purge(BETES,0)
if MODE==3: cmd('sneak'); XC,YC=map(int,re.search(r'coffre=(\d+),(\d+)',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','make.log'),encoding='utf-8',errors='replace').read()).groups()); usex(XC,YC,0,128); shot(N+'coffre'); P('Crocheter'); shot(N+'carte'); leave(); sfall('boboucar',1)
else:
    cmd(f'tele {h(119,84)} 0',wait=2.5); shot(N+'temur'); meet('Temur',0)
    if MODE==1: P('Se battre'); purge('Temur',0); sfall('botemfin',1)
    else: P("l'étiquette"); shot(N+'temur2'); P('Tolui est vivant'); shot(N+'temur3'); leave(); sfall('botemfin',2)
passe(124,83,0,(GR,1,0)); shot(N+'nid'); print('  nid',[(q[0],q[1],q[2]) for q in folk(1)]); purge(BETES,1); usex(98,74,1,S+1019); shot(N+'riviere'); P('Comparer'); leave(); sfall('boptgrot',1)
passe(131,96,1,(GR,0,1)); passe(139,96,0,(SO,0,1))
if MODE<3:
    meet('Sarna',0); shot(N+'jugement')
    if MODE==1: P("L'eau claire continue"); P('avant eux')
    else: P('Il portera'); shot(N+'porte'); P('Le regarder partir'); P('préviendrai')
    leave(); sfall('bokhalli',1)
# le Gue
go(GU,60,110,0); time.sleep(1); at(98,108,0,'gue'); meet('Agnes',0); shot(N+'agnes'); P('géomètre'); leave(); meet('Jonas',0); shot(N+'hask'); P('Willem Haas')
if MODE==1:
    P('Je reste'); leave(); time.sleep(3); cmd(f'tele {h(130,106)} 0',wait=3); shot(N+'nuit'); meet('Khan de la',0); P('Se battre'); purge('Khan',0); sfall('boconvoi',3); meet('Jonas',0); P('Le carnet'); leave()
if MODE==2: P('réfléchis'); P('voir cette roue'); P('Refaire le moyeu'); P("J'ai écouté"); P('Willem Haas'); P('La roue tourne'); shot(N+'roue'); leave()
if MODE==3: P('sacoche'); leave()
sfall('bocargeo',1)
# la ligne, puis la grille
go(D2,133,114,0); meet('Samuel Ott',0); P('morceau de carte' if MODE==3 else 'ce que tu as trouvé'); shot(N+'ligne'); leave(); sfall('boligne_',1)
if MODE==3: meet('Ruth Maddox',0); P('une idée'); P('Envoyez vos hommes'); shot(N+'maddox'); leave(); go(SO,62,109,0); meet('Ames',0); shot(N+'ames'); P('Repliez'); shot(N+'ames2'); leave(); sfall('boprises',4)
if MODE==2: go(D1,104,110,0); time.sleep(1); check(seen('Temur'),'Temur porte de l eau en ville'); shot(N+'porteur')
if MODE==1: go(D1,124,96,0); time.sleep(1); check(seen('ruban') or seen('Nell'),'les evades sont en ville'); shot(N+'evades')
go(DH,86,94,0); time.sleep(1); shot(N+'ravin0'); at(103,91,0,'ravin'); usex(104,86,0,S+584); shot(N+'grille'); P('Gratter'); shot(N+'grille2'); leave(); sfall('bogrillv',1)
go(D2,81,90,0); meet('lène Darkwater',0); P("C'est un abri"); shot(N+'abri'); leave(); sfall('bosoif__',3); gv(253,3)
print('ECHECS',FAIL)
