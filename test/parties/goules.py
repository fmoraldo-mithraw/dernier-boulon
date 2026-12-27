# Les goules de Neuf-Cents s'installent chez Moise : elles y sont, et elles ne sont plus la-bas. Carte deja visitee, donc comme dans une partie commencee.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def many(w): return len([p for p in folk(0) if w in p[0] and not p[3] and not p[4]])
new(); go(175,90,99,0); check(many('Nouvel habitant')==0,'personne avant'); go(183,100,96,0); a=many('Goule bien'); print('Neuf-Cents avant',a)
cmd('setg 640 7'); go(175,90,99,0); n=many('Nouvel habitant'); print('Bonne-Entente',n); check(n==12,'douze goules a Bonne-Entente'); check(many('44')==1,'et Monsieur 44'); shot('g0'); cmd('tele %d 0'%h(74,97),wait=1); shot('g1'); cmd('tele %d 0'%h(110,99),wait=1); shot('g2')
meet('44',0); shot('g3'); close(); go(183,100,96,0); b=many('Goule bien'); print('Neuf-Cents apres',b); check(b in(a//2,a-a//2),'la moitie de Neuf-Cents est partie'); check(many('44')==0,'44 aussi'); go(175,90,99,0); check(many('Nouvel habitant')==12,'toujours douze au retour')
print('ECHECS',FAIL)
