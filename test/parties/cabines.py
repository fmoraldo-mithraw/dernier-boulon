# Les ascenseurs des ruines s'ouvrent quand on entre a pied dans la cabine, a chaque etage ; on peut remonter.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def clear(e):      # les dormeurs attaquent des l'arrivee, et en plein combat la cabine ne parle pas
    for p in folk(e):
        if not p[3]: cmd('kill %d %d'%(h(p[1],p[2]),e),wait=.1)
    for _ in range(3): key('space'); time.sleep(.6)
    key('Return'); time.sleep(1)
new(); cmd('setg 685 12','sets boecfina 1')
for m,e,x,y,name in ((188,0,97,114,'4'),(188,1,79,72,'5'),(189,0,79,72,'7'),(189,1,91,84,'8')):
    go(m,x+1,y+4,e); time.sleep(1.5); clear(e); cmd('endcombat','heal'); n=len(log()); cmd('tele %d %d'%(h(x,y),e),wait=3); t=log()[n:]; check('La cabine est l' in t,'niveau '+name); show(); shot('k'+name[0]+name[-1]); 
    if name=='4': pick("Remonter"); time.sleep(5); OPEN[0]=0; k=len(log()); cmd('where'); check('map 174' in log()[k:],'on remonte a l abri 47')
    else: pick('Rester'); close()
print('ECHECS',FAIL)
