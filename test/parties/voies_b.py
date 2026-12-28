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
# Les voies sans Discours : poteau, relique 214, Violette, Pipo, Moise.
new(); cmd('stat 7 900','heal','give 41 3000','setg 685 1','stat 6 10','sk 8 280','sk 9 280','sk 10 280','sk 11 280','sk 7 280','sk 14 0')
print('=== le poteau'); go(178,92,106,0); meet('Fulbert',0); dit('Glisser un pétard'); shot('f0'); bye(); gv(639,6)
print('=== Moise'); go(175,104,112,0); cmd('sets bochamoi 1','setg 690 1'); meet('Moïse',0); bye(); meet('Moïse',0); print(opts()); dit('tenait un journal') ; dit('soulever la planche'); shot('f1'); bye(); time.sleep(2)
print('=== Violette'); go(183,130,100,0); meet('Violette',0); (dit('point faible') if 'point faible' in opts() else print('   menu :',opts())); shot('f2'); bye()
print('=== la relique'); cmd('sets boreliqu 2','sets boepreuv 4'); go(182,100,98,2); meet('Mélisande',2); dit('veut des élèves'); dit('crocheter la grille'); shot('f3'); bye(); sv('boreliqu',3)
print('ECHECS',FAIL)
