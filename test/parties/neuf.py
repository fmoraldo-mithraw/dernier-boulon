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
def nuit():      # il est neuf heures passees
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return True
        cmd('hours 1',wait=.5)
    print('!!! pas de nuit'); return False
# Les combinaisons du 47, les objets d'histoire dans le sac, la robe et l'armure de Blandine, la voiture a l'ecart du stand.
def sac(): n=len(log()); cmd('inv',wait=1); return log()[n:]
def art(pid): n=len(log()); cmd('dessin %d'%pid,wait=.6); m=re.findall(r'dessin (\d+) (\d+) (\S+)',log()[n:]); return m[-1] if m else ('','','')
new(); cmd('stat 7 900','heal','give 41 3000','sk 7 130','sets boaccuei 1')
print('=== les 47'); go(174,104,90,0); time.sleep(4); close(); OPEN[0]=0; shot('c0'); cmd('tele %d 0'%h(112,84),wait=1.5); shot('c1'); go(174,86,96,1); shot('c2'); go(174,96,90,2); shot('c3')
print('=== les objets'); cmd('sets boamisid 1','sets boamiris 4','sets boamibla 3','sets bobouton 1','sets bojoint_ 1','sets bogrpain 1','sets boreveil 1','sets botampon 1'); time.sleep(4); n=len(log()); shot('o0'); key('i'); time.sleep(1.5); shot('o1'); key('Escape'); print(sac()[:900])
cmd('sets boamisid 3','sets boamiris 5'); time.sleep(4); key('i'); time.sleep(1.5); shot('o2'); key('Escape')
print('=== Blandine'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); pick('deux'); pick('souvent nécessaire'); pick('Alors, courez'); bye(); go(186,113,92,0); cmd('porte 131 17',wait=2.5); a=art(131); print(a); check(a[2].startswith('nfbrlp'),'hors combat, sa robe'); shot('b0')
mate(131); dit("J'ai une consigne"); dit('Gardez votre armure visible'); shot('b1'); bye(); time.sleep(2); a=art(131); print(a); check(a[2].startswith('hfcmbt'),'visible si on le demande'); shot('b2')
mate(131); dit("J'ai une consigne"); dit('remettre votre robe'); bye(); time.sleep(2); a=art(131); check(a[2].startswith('nfbrlp'),'de nouveau la robe'); cmd('stat 7 900','heal'); key('a'); time.sleep(2); shot('b3'); a=art(131); print('combat',a); key('Return'); time.sleep(1); cmd('endcombat','heal'); key('space'); time.sleep(3); a=art(131); print('combat, son tour',a); shot('b4'); key('Return'); time.sleep(2)
print('ECHECS',FAIL)
