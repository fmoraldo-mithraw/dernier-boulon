import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# On marche sur la plate-forme du bunker : le panneau a boutons s'ouvre, et chaque bouton mene a son etage.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def floor(): n=len(log()); cmd('where',wait=.8); import re; m=re.findall(r'elev (\d)',log()[n:]); return int(m[-1]) if m else -1
new(); go(182,101,94,0); time.sleep(2)
for frm,k,to,py in ((0,'2',1,87),(1,'3',2,82),(2,'1',0,82)):
    cmd('tele %d %d'%(h(101,py+7),frm),wait=3); cmd('tele %d %d'%(h(100,py+3),frm),wait=3); shot('panneau%d'%frm); key(k); time.sleep(4); f=floor(); check(f==to,'de %d a %d (arrive en %d)'%(frm,to,f))
cmd('tele %d 0'%h(101,94),wait=3); shot('arrivee'); check(floor()==0,'le panneau ne se rouvre pas tout seul')
print("ECHECS",FAIL)
