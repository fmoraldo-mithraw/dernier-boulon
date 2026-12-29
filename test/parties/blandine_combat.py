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
# Blandine garde ses bras leves en plein combat, dans chacune de ses sept armures (Fabien : elle les perdait des le premier tour).
def sac(): n=len(log()); cmd('inv',wait=1); return log()[n:]
def art(pid): n=len(log()); cmd('dessin %d'%pid,wait=.6); m=re.findall(r'dessin (\d+) (\d+) (\S+)',log()[n:]); return m[-1] if m else ('','','')
new(); cmd('stat 7 900','heal','give 41 3000','sk 7 130','sets boaccuei 1')
print('=== Blandine a decouvert'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); pick('deux'); pick('souvent nécessaire'); pick('Alors, courez'); bye(); go(185,84,112,0); time.sleep(2)
NOMS={'cuir':(1,'blleat'),'blouson':(74,'blvaul'),'metal':(2,'blmeta'),'combat':(17,'nablue'),'assistee':(3,'blpowr'),'avancee':(348,'bladvp'),'robe':(113,'blrobe')}
for name,(pid,want) in NOMS.items():
    cmd('tele %d 0'%h(84,112),wait=1); cmd('porte 131 %d'%pid,wait=2.5); a=art(131); check(a[2].startswith(want),name+' : son dessin, au calme ('+a[2]+')')
    cmd('cree 16 104 112 0 249 0 0 0',wait=.6); n=len(log()); cmd('bagarre 249 0',wait=.4)
    for k in range(5): shot('bc_%s%d'%(name,k))
    a=art(131); check(a[2].startswith(want),name+' : son dessin, au combat ('+a[2]+', arme '+a[1]+')')
    for q in folk(0):
        if not q[3] and 'corpion' in q[0]: cmd('kill %d 0'%h(q[1],q[2]),wait=.2)
    cmd('endcombat','heal'); time.sleep(1)
# en cuir et a mains nues, elle charge : la course elle-meme, pendant le combat
cmd('tele %d 0'%h(84,112),wait=1); cmd('porte 131 1',wait=2.5); cmd('arme 131 0',wait=1); cmd('cree 16 112 104 0 249 0 0 0',wait=.6); cmd('bagarre 249 0',wait=.4); time.sleep(3)
for tour in range(3):
    key('space',wait=.1)
    for k in range(10): shot('bc_course%d%d'%(tour,k))
a=art(131); check(a[2].startswith('blleat'),'cuir : son dessin, apres la charge ('+a[2]+')')
print('ECHECS',FAIL)
