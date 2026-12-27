import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Les deux autres compagnons : Sidonie (trois signatures, l'accord de la capitaine, la paie, la greve) et Classeur 9 (la panne, la releve, le rangement).
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):      # un compagnon bouge : on lui parle par son prototype
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas'); FAIL.append(('compagnon',pid))
def said(w,n): return w in log()[n:]
def opts(): return ' | '.join(options()[0].values())
def tries(text,ok,var=None,n=8):      # un jet : on recommence le lendemain
    for _ in range(n):
        if not pick(text): return False
        t=opts(); 
        if any(o in t for o in ok): return True
        bye(); cmd('days 1',wait=1.5); return None
def team(t,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
def wipe(t,e=0):
    for _ in range(4):
        l=team(t,e)
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)
    key('Return'); time.sleep(1)
new(); cmd('stat 6 10','give 41 3000','give 75 1','give 124 2','give 106 1','sets bofondc_ 1','sets bovuaugu 1')
print('=== Classeur 9, en panne'); go(188,133,84,1); wipe(241,1); cmd('heal'); shot('c0'); meet('Classeur',1); shot('c1'); check(pick('avec tes outils'),'on peut le reparer')
for _ in range(6):
    if 'Pas récemment' in opts(): break
    bye(); cmd('days 1',wait=1.5); meet('Classeur',1); pick('avec tes outils')
check('Pas récemment' in opts(),'il remarche'); shot('c2'); check(pick('Venez avec moi'),'il est de service'); shot('c3'); check(pick('toujours un Delmas'),'le Delmas du dessus'); bye(); gv(447,1)
print('=== Auguste signe'); go(174,86,92,1); meet('Auguste',1); check(pick('sa relève'),'la releve'); shot('c4'); bye()
print('=== releve'); go(188,133,84,1); meet('Classeur',1); check(pick('ordre de relève'),'l ordre'); shot('c5'); bye(); gv(447,2); meet('Classeur',1); check(pick('en route, Classeur'),'il vient'); shot('c6'); pick('Rangez'); bye()
print('=== il range'); n=len(log()); cmd('days 1',wait=3); shot('c7'); check(said('a rangé quelque chose',n),'il range le sac'); go(173,100,104,0); shot('c8'); check(any('Classeur' in p[0] for p in folk(0)),'il suit a Dernier Boulon')
mate(129); shot('c9'); check(pick('Où avez-vous mis'),'ses tiroirs'); shot('c10'); pick('plus clair'); check(pick('Que disent les archives'),'le lieu'); shot('c11'); bye()
print("ECHECS",FAIL)
