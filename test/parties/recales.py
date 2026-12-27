# Les recales parlent avant de se battre ; soignes, ils laissent passer ; refuses, ils attaquent.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
new(); cmd('sk 7 280'); cmd('sets boepreuv 3'); n=len(log()); go(182,48,117,0); check('Quatre personnes attendent' in log()[n:],'on les annonce'); shot('q0'); n=len(log()); cmd('tele %d 0'%h(62,108),wait=3); check('LE DISQUE' in log()[n:],'Marguerite parle la premiere'); OPEN[0]=1; show(); shot('q1'); pick('Qui êtes'); pick('presque'); pick('Laissez-moi regarder'); shot('q2'); close(); go(173,66,110,0); go(182,48,117,0); check(not [p for p in folk(0) if ('recal' in p[0] or 'Marguerite' in p[0]) and not p[4] and not p[3]],'soignes, ils sont partis')
print('ECHECS',FAIL)
