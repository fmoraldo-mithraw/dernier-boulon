# Frere Anselin trouve avant la quete : il dit qui il est, il suit, Hautmont paie. Et un bac de champignons ordinaire repond.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
new(); go(187,84,54,1); n=len(log()); meet('Anselin',1); shot('n0'); pick('Qui êtes-vous'); shot('n1'); pick('Je vous ramène'); shot('n2'); pick('Restez'); gv(171,2)
n=len(log()); usex(95,62,1,33554432+889); check('tombe en poussière' in log()[n:],'un bac ordinaire repond'); shot('n3')
cmd('sets bopatrou 3'); go(182,100,98,2); meet('Hautmont',2); pick('un de vos frères'); shot('n4'); close(); gv(171,4)
print('ECHECS',FAIL)
