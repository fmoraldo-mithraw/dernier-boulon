# La Soif, acte 1 (mode 2). MODE=1 : par la force (camp tue, Station, Ott sauve par l'aveu sur la garnison, Khans d'en bas tues) ; 2 : par la parole ; 3 : par l'ombre (reserves brulees, etage noye, foule qu'on laisse faire).
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE=int(os.environ.get('MODE') or re.search(r'soif_?(\d)?',sys.argv[0]).group(1) or 1)
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,D3,PO,CK,CC,NC=[number(n) for n in ('depot1','depot2','depot3','pompe','campkh','collec','ncr2')]; N=f's{MODE}_'
def P(t): check(pick(t),'reponse : '+t[:50])
def seen(name,e=0): return any(name in q[0] and not q[3] and not q[4] for q in folk(e))
def sfall(name,n):
    k=len(log()); cmd('gets '+name); m=re.findall(name+r' = (-?\d+)',log()[k:]); check(bool(m) and int(m[-1])==n,f'{name} = {m[-1] if m else "?"} (attendu {n})')
def at(x,y,e,n): cmd(f'tele {h(x,y)} {e}',wait=1.3); shot(N+n)
def kill(name,e=0):
    for _ in range(14):
        if not seen(name,e): break
        slay(name,e,1)
    cmd('endcombat','heal'); cmd('hours 1'); time.sleep(3)
new(); cmd('give 41 900','give 40 5','give 51 1','stat 4 8','stat 1 8','stat 0 8'); [cmd(f'sk {k} 220') for k in (7,8,9,11,12,13,14)]
# le senateur, puis la ville
go(NC,139,89,0); time.sleep(2); meet('Howard Tibbets',0); shot(N+'tibbets'); P('Du travail'); shot(N+'tibbets2'); P("J'y vais")
go(D2,109,80,0); at(109,80,0,'claire'); check(not seen('Harlan'),'pas de foule'); usex(109,76,0,S+365); P('Boire'); leave()
meet('lène Darkwater',0); shot(N+'maire'); P('Les Khans vous causent'); P('au commandant'); P('Je vois'); leave()
meet('Samuel Ott',0); shot(N+'ott'); P('tout seul'); leave()
at(112,145,0,'garnison'); check(seen('Soldat'),'la garnison est la')
meet('Ruth Maddox',0); shot(N+'maddox'); P('Quel genre'); P('Combien sont-ils'); P("D'accord"); shot(N+'mission'); P("J'y vais")
gv(200,1); go(D1,97,139,0); go(D2,112,145,0); check(not seen('Soldat'),'la garnison est partie')
# le camp
go(CK,60,109,0); time.sleep(1); at(66,110,0,'camp_arrivee'); usex(132,104,0,S+5); shot(N+'ronds'); leave()
if MODE==3:
    m=re.findall(r'hour (\d+)',cmd('hour',wait=.3)); cmd('hours %d'%((23-(int(m[-1])//100 if m else 12))%24),wait=.5)
    usex(122,78,0,S+402); shot(N+'reserves'); P('Y mettre le feu'); shot(N+'feu'); leave()
else:
    cmd(f'tele {h(100,110)} 0',wait=2.5); shot(N+'camp'); meet('Tolui',0)
    if MODE==1: P('Se battre'); kill('Tolui'); kill('Khan')
    else: P('coucher cinquante'); P('tentes vides'); shot(N+'camp_part'); leave()
time.sleep(2); sfall('bocampba',{1:3,2:1,3:1}[MODE]); gv(200,2); cmd(f'tele {h(100,110)} 0',wait=1.5); shot(N+'camp_apres'); check(not seen('Tolui'),'Tolui parti ou mort')
if MODE==1: meet('Khan bless',0); shot(N+'blesse'); P('Qu\'est-ce qui a march'); P('stimpak'); P('Ne bouge pas')
# le retour
if MODE==3: go(D2,112,145,0); meet('Ruth Maddox',0); P('brûlé leurs réserves'); P('à moitié vide'); shot(N+'comprend'); P('Sauter dans le chariot')
else:
    go(D1,97,139,0); time.sleep(2); shot(N+'alerte'); check(options() is not None,'Briggs arrive'); OPEN[0]=1; P('Sauter dans le chariot')
sfall('boalertd',1)
# la Station
time.sleep(5); OPEN[0]=1; k=len(log()); cmd('where'); check(f'map {PO} ' in log()[k:],'le chariot mene droit a la Station'); shot(N+'dernier_fut'); check('Sept' in (options()[1] or ''),'le dernier fut est verse sous nos yeux')
if MODE==1: P('Se battre'); kill('Khan')
else: P("Qu'est-ce que vous avez mis"); P("Vous avez vu l'herbe"); shot(N+'fuite'); leave()
[P(z) for z in ('Se battre','Regarder dans le tuyau') if z in str(options()[0])]; OPEN[0]=0; time.sleep(2); time.sleep(6); sfall('bosoif__',1); sfall('boeaudep',2); gv(252,1); cmd(f'tele {h(104,99)} 0',wait=1); time.sleep(5); shot(N+'station_apres')
OPEN[0]=0; meet('Danvers',0); P("Qu'est-ce que vous allez"); shot(N+'danvers'); P('Prendre les balles'); time.sleep(2); leave(); sfall('bodanver',2); cmd('sets bokelvu_ 1','sets bokelsor 1')   # Danvers parle le premier, donne son fusil et s'en va
# la ville
go(D2,109,80,0); at(109,81,0,'brune'); time.sleep(4); shot(N+'brune2'); check(seen('Harlan'),'la foule est devant chez Ott'); usex(109,76,0,S+365); shot(N+'seau'); leave()
meet('lène Darkwater',0); shot(N+'maire_brune'); P('Des fûts'); P('chercher à savoir'); leave()
meet('Ruth Maddox',0); shot(N+'maddox_faute'); P('"il"'); leave()
if MODE==1: meet('Harlan',0); shot(N+'pike'); P('Ce sont les Khans'); P('Maddox les avait tous'); shot(N+'pike2'); leave()
if MODE==2: meet('Samuel Ott',0); P('de quoi le prouver'); leave(); meet('Harlan',0); P('Montrer le registre'); shot(N+'pike2'); leave()
if MODE==3: meet('Harlan',0); P("Je ne m'en mêle pas"); P("S'écarter"); shot(N+'pendu'); leave()
time.sleep(1.5); check(not seen('Harlan'),'la foule est partie'); check(seen('Samuel Ott')==(MODE!=3),'Ott vivant' if MODE!=3 else 'Ott est mort')
go(D1,99,70,0); time.sleep(1); shot(N+'hopital'); meet('Lena Abbott',0); shot(N+'abbott'); P("Comment l'arr"); leave()
go(PO,106,93,0); usex(104,90,0,S+904); shot(N+'pompe'); P('Tordre' if MODE==1 else 'Couper la pompe'); leave(); go(D2,109,80,0); at(109,81,0,'sec')
print('ECHECS',FAIL)
