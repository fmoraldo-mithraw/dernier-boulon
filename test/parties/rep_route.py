import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Le Tribut et le Relais : la brahmine a ramener, la troisieme colonne, la rancon.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def at(): n=len(log()); cmd('where',wait=1); m=re.findall(r'map (\d+) elev (\d) tile (\d+)',log()[n:]); return tuple(int(z) for z in m[-1]) if m else (0,0,0)
def seen(w,n): return w in log()[n:]
def up(x,y,e): cmd('tele %d %d'%(h(x,y),e),wait=1.5)
def team(t,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
def wipe(t,e=0):
    for _ in range(4):
        l=team(t,e)
        if not l: return
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
S=33554432
new(); cmd('days 3'); cmd('give 41 6000')
for k in (6,7,8,9,10,11,12,13,14,15): cmd('sk %d 280'%k)
print('=== la brahmine'); go(182,110,113,0); meet('On',0); pick('prochain tribut'); shot('bra0'); pick('chercher une brahmine'); shot('bra1'); pick('en un morceau' if False else 'enti'); bye()
n=len(log()); go(178,84,116,0); shot('bra2'); cmd('talk %d 0'%h(84,113),wait=2); time.sleep(2); check(seen('Tu paies',n),'achetee')
go(182,64,116,0); time.sleep(2); shot('bra3'); k=len(team(239)); print('chiens',k); check(k==4,'quatre chiens'); cmd('heal'); wipe(239); time.sleep(3)
for x in (70,76,82,88,94,100,106,110): cmd('tele %d 0'%h(x,114),wait=.5); cmd('heal'); time.sleep(5)
time.sleep(5); shot('bra4'); meet('On',0); pick("n'est pas complet"); shot('bra5'); pick('La voil'); shot('bra6'); bye(); gv(495,2)
print('=== colonne et rancon'); meet('odore' if False else 'obald',0); shot('the1'); pick('Pourquoi deux'); shot('the2'); pick('Quatre jours'); bye(); gv(91,1)
go(184,99,102,0); meet('Carmin',0); pick('deux colonnes'); shot('col1'); pick('voir Th'); bye(); gv(97,1)
meet('Carmin',0); pick('jeune homme'); pick('vos comptes'); shot('ran1'); pick('vingt-huit'); shot('ran2'); pick('Je reviens'); bye()
n=len(log()); cmd('hours 14'); go(182,83,113,0); go(184,95,79,0); shot('rem1'); meet('mi',0); shot('rem2'); pick('Suis-moi'); shot('rem3'); pick("couter s"); bye(); time.sleep(3); print('rancon'); cmd('gvar 91')
go(182,83,113,0); meet('obald',0); shot('the3'); bye()
cmd('sets borancon 1'); cmd('sets boranmer 0'); meet('obald',0); pick('la m'); pick('envoy'); shot('col2'); pick('Le puits'); bye()
go(184,99,102,0); meet('Carmin',0); pick("J'ai l'itin"); shot('col3'); pick('Nulle part'); pick('Mentir'); shot('col4'); bye(); gv(97,4)
cmd('days 3'); n=len(log()); go(182,83,113,0); go(184,99,102,0); shot('col5'); check(seen('trois lignes',n),'trois hommes de moins')
print('=== la caravane'); cmd('sets bocolonn 3','sets borancon 1'); go(182,100,103,0); cmd('days 3'); go(184,99,102,0); n=len(log()); go(182,83,114,0); shot('car1'); check(seen('assiettes propres',n),'plus de chariots')
go(184,99,102,0); meet('Carmin',0); pick('Qui paie'); shot('car2'); pick('Aller le lui dire'); bye(); meet('mi',0); shot('car3'); pick('vendu son itin'); shot('car4'); bye()
print("ECHECS",FAIL)
