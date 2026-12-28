import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
S=33554432
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas'); FAIL.append(('compagnon',pid))
def opts(): return ' | '.join(options()[0].values())
def sv(k,v):
    for t in range(7):      # apres un combat, la carte ne fait ses comptes qu'une fois le combat referme
        n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:])
        if m and int(m[-1])==v or k not in('boagents','bovoleur','bohuitem','bofouill'): break
        key('space'); time.sleep(2); cmd('endcombat','heal'); time.sleep(4)
    check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else log()[n:][-80:]))
def dit(text,what=None): check(pick(text),what or text)
def nuit():      # il est neuf heures passees
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return True
        cmd('hours 1',wait=.5)
    print('!!! pas de nuit'); return False
def wipe(t,e=0):
    for _ in range(5):
        n=len(log()); cmd('who %d'%e,wait=1.5); l=[(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)
    key('Return'); time.sleep(1); cmd('endcombat','heal'); time.sleep(8)
def bande(texte):      # la bande parle la premiere
    for _ in range(14):
        if '[REPLY]' in log(): show(); OPEN[0]=1
        if texte in opts(): return True
        time.sleep(1)
    return False
# L'amitie de Classeur 9 (trois noms, le bon, sa fille), et une joueuse : ni Sidonie ni Blandine ne lui font la cour.
def team(t,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
def wipe(t,e=0):
    for _ in range(4):
        l=team(t,e)
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)
    key('Return'); time.sleep(1)
new(); cmd('days 2','stat 6 10','give 41 3000','sets bofondc_ 1','sets boclasse 3')
print('=== il vient'); go(188,133,84,1); wipe(241,1); cmd('heal'); meet('Classeur',1); shot('c0'); dit('en route, Classeur'); pick('Rangez'); bye(); sv('boclasse',4)
mate(129); dit('aucun nom'); shot('c1'); dit('une liste'); bye(); sv('boamicla',1); gv(287,1)
print('=== la fiche'); go(188,75,126,0); wipe(241,0); wipe(242,0); cmd('heal'); cmd('tele %d 0'%h(75,126),wait=1.5); shot('c2'); usex(74,124,0,S+803); shot('c3'); dit('service du courrier'); shot('c4'); dit('Noter les trois'); OPEN[0]=0; close(); sv('boamicla',2)
print('=== un mauvais nom'); go(173,100,104,0); mate(129); dit("J'ai trois noms"); shot('c5'); dit('Emile Pons'); shot('c6'); bye(); mate(129); check("J'ai trois noms" not in opts(),'pas deux essais le meme jour'); bye(); cmd('days 1',wait=2)
mate(129); dit("J'ai trois noms"); dit('Raymond Lenoir'); shot('c7'); dit("J'en connais une"); shot('c8'); bye(); sv('boamicla',3); go(183,126,84,0); meet('Ginette',0); dit('Il est en retard'); shot('c8b'); bye(); go(188,110,92,1); wipe(241,1); time.sleep(2); shot('g0'); meet('Unité 8',1); shot('g1'); dit('Comment s'); pick('écrit, oui'); dit('211 retards'); shot('g2'); pick('Faire un pas'); dit('Ce badge'); pick('Te battre'); OPEN[0]=0; cmd('stat 7 900','heal'); time.sleep(3); shot('g3'); wipe(257,1); time.sleep(2); sv('bohuitem',3); cmd('heal')
print('=== Ginette'); go(183,126,84,0); meet('Ginette',0); shot("c9"); dit("Il est en retard"); shot('c10'); bye(); sv('boamicla',4); mate(129); dit('ce café'); shot('c11'); dit('Raymond'); bye(); sv('boamicla',5); gv(287,2); gv(447,4)
meet('Ginette',0); shot('c12'); bye()
print('=== le Pip-Boy'); close(); key('p'); time.sleep(1.5); shot('c13'); key('Escape')
print('ECHECS',FAIL)
