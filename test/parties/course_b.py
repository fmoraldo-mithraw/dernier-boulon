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
print('=== Blandine a decouvert'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); pick('deux'); pick('souvent nécessaire'); pick('Alors, courez'); bye(); go(185,84,112,0); time.sleep(2)
def court(p,a,b):
    cmd('tele %d 0'%h(*a),wait=1); time.sleep(3); mate(131); dit("J'ai une consigne"); dit('Attendez-moi ici'); bye(); time.sleep(1); meet('Blandine',0); cmd('tele %d 0'%h(*b),wait=1); dit('On repart'); OPEN[0]=0
    for k in range(9): shot('%s%02d'%(p,k)); 
    time.sleep(1)
for p,q,a in (('c',17,'nablue'),('p',3,'blpowr'),('m',2,'blmeta')):
    cmd('porte 131 %d'%q,wait=2.5); n=len(log()); cmd('dessin 131',wait=.8); check(a in log()[n:],'armure %d : son dessin aux bras leves'%q); court(p,(84,112),(106,107))
print('ECHECS',FAIL)
