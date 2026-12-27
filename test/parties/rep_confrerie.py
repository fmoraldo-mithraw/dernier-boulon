import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Reputations de la Confrerie : la patrouille perdue, la relique 214.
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
cmd('sets boepreuv 4','sets botrapou 1','sets bopuisou 1','sets bostaoff 1'); go(182,101,94,0); up(119,81,2)
meet('Hautmont',2); pick('Tout le monde est rentr'); shot('pat1'); bye(); gv(171,1)
go(187,118,112,0); up(137,92,1); time.sleep(1); wipe(238,1); cmd('heal'); time.sleep(4); print('betes',len(team(238,1))); go(182,101,94,0); go(187,118,112,0); up(75,75,1); time.sleep(2); shot('pat2'); meet('Anselin',1); shot('pat3'); pick('Examiner'); shot('pat4'); cmd('give %d 1'%0) if False else None; pick('Je vais chercher'); bye()
meet('Anselin',1); pick('Hautmont m'); pick('Restez pr'); bye()
for x,y in ((84,64),(92,60),(104,68),(112,74),(122,80),(132,82),(138,90),(140,94)):
    up(x,y,1); cmd('heal'); time.sleep(4)
time.sleep(6); shot('pat5'); gv(171,3)
go(182,101,94,0); up(119,81,2); meet('Hautmont',2); pick('un de vos fr'); shot('pat6'); bye(); gv(171,4)
print('=== relique'); up(89,87,2); shot('rel1'); usex(88,84,2,S+803); shot('rel2'); pick('Le savoir'); pick('Douze'); shot('rel3'); pick('Tous les vingt-huit'); shot('rel4'); pick('archiviste'); bye(); gv(239,2)
meet('lisande',2); pick('relique 214 veut'); pick('registre des naissances'); shot('rel5'); pick('bonne'); bye(); print('relique',log().count('CINQUANTE'))
go(176,98,109,0); shot('ecole'); go(182,101,94,0); up(89,87,2); n=len(log()); cmd('use %d 2 %d'%(h(88,84),S+803),wait=1); check(seen('nothing',n),'la relique est partie')
cmd('days 10'); n=len(log()); go(176,98,109,0); shot('ecole2'); check(seen('autocollant',n),'les cendres'); n=len(log()); go(182,101,112,0); shot('menthe'); check(seen('menthe',n),'la menthe')
print("ECHECS",FAIL)
