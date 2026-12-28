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
    n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]) or re.findall(r'%s\D+(-?\d+)'%k,log()[n:]); check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else log()[n:][-80:]))
def dit(text,what=None): check(pick(text),what or text)
def jour(k=1): bye(); cmd('days %d'%k,wait=2)
# Les voies sans Discours : trappe, Ferdinand, Auguste, Paulin, Brandt.
new(); cmd('stat 7 900','heal','give 41 3000','setg 685 1','stat 6 10','sk 8 280','sk 9 280','sk 10 280','sk 13 280','sk 7 280','sk 14 0','sets boaccuei 1','setg 680 3','setg 689 1')
print('=== Brandt'); go(174,105,84,0); cmd('sets bosante_ 1','sets bopasse_ 1','sets bocertif 1'); meet('Brandt',0); bye(); meet('Brandt',0); print(opts()); dit(next((o for o in options()[0].values() if 'ascenseur' in o or 'badge' in o),'badge')); dit('boîte à badges'); shot('e0'); dit("Descendre avant"); bye(); sv('boacces_',1); sv('boalerte',1)
print('=== Auguste'); go(174,86,92,1); cmd('setg 687 1'); meet('Auguste',1); dit("clé de l'armoire" if "clé de l'armoire" in opts() else 'armoire'); dit('Prendre la clé dans le tiroir'); shot('e1'); dit('de vos lunettes'); bye()
print('=== Paulin'); go(174,96,90,2); meet('Paulin',2); dit('en un seul iguane'); shot('e2'); bye(); cmd('sets bovalid_ 1'); meet('Paulin',2); dit("se vide dix minutes"); dit('Démonter la cloche'); shot('e3'); bye(); sv('bosalle_',1)
print('ECHECS',FAIL)
