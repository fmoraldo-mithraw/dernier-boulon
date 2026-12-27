import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Reputations de Providence : l'office, la caisse vide, le mur.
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
go(177,102,102,0); meet('Dame F',0); pick('Comment devient-on'); shot('off1'); pick('Trois offrandes'); bye()
meet('raphin',0); pick('offrande'); pick("L'encens" if False else 'tiquette'); bye()
meet('Fulgence',0); pick('offrande'); pick('Et dans ce tiroir'); shot('off2'); bye()
meet('Honorine',0); pick('offrande'); pick('soixante dollars de ta poche'); shot('off3'); bye()
meet('Dame F',0); pick('trois offrandes'); bye(); gv(378,2)
meet('Dame F',0); pick("pour l'office"); pick("l'heure"); pick('se reprocher'); pick('tions l'); shot('off4'); bye(); gv(378,3)
meet('Dame F',0); pick('table du M'); shot('off5'); pick('Gardez votre chaise'); shot('off6'); bye(); gv(378,5)
print('=== caisse'); cmd('setg 669 1'); meet('Honorine',0); pick('surveillez les caisses'); pick("s'approche des caisses"); bye()
meet('raphin',0); pick('Une caisse est arriv'); bye(); meet('Hilaire',0); shot('cai1'); pick('quelque chose de blanc'); bye()
meet('Honorine',0); pick('Je sais qui'); shot('cai2'); pick('Le brigadier'); shot('cai3'); bye(); gv(95,3)
print('=== mur'); meet('Fulgence',0); pick('vous attaquait'); shot('mur1'); pick('de la d'); pick('Il faut trois choses'); shot('mur2'); pick('Poser les pi'); shot('mur3'); bye()
if gv(94,1): pass
meet('Fulgence',0); pick("Qu'est-ce qu'il reste"); pick('policiers par quel bout') if False else pick('Apprendre aux policiers'); bye()
meet('Fulgence',0); pick("Qu'est-ce qu'il reste"); pick('Providence est pr'); shot('mur4'); pick('Sortir'); bye(); up(70,103,0); time.sleep(12); shot('mur5'); k=len(team(235)); print('assaillants',k); check(k==4,'quatre assaillants, deux preparations')
cmd('heal'); wipe(235); time.sleep(3); gv(94,3); shot('mur6'); go(173,100,103,0); go(177,130,96,0); meet('Fulgence',0); pick("C'est fini"); shot('mur7'); pick("C'est votre village"); bye(); gv(94,4)
go(173,100,103,0); cmd('days 8'); n=len(log()); go(177,60,110,0); shot('mur8'); check(seen('huit pas',n),'le chantier')
print("ECHECS",FAIL)
