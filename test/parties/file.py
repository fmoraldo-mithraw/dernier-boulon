# La file des Pas-Encore : chacun a sa conversation ; le numero 3 est debout ; il tombe ou s'en va selon l'histoire.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
new(); go(181,98,100,0); shot('f0')
for n,t,s in (('Séverine','Vous êtes juste devant','f1'),('Ernest',"Pourquoi est-ce que vous n'avancez",'f2'),('Gaétan','Les cabinets sont là-bas','f3'),('Yvonne','On gagne sa vie','f4'),('Julien','Quel petit','f5'),('Philibert','Tendre la main','f6')):
    r=meet(n,0); check(bool(r),n+' parle'); pick(t); shot(s); close()
t=log(); check('Je suis la première' in t and 'trente dollars' in t,'les textes')
def three(): return [p for p in folk(0) if (p[1],p[2])==(102,97)]
check(any('3' in p[0] and not p[3] and not p[4] for p in three()),'le numero 3 est debout'); print(three())
cmd('setg 650 3'); go(173,66,110,0); go(181,98,100,0); print(three()); check(any(p[3] for p in three()),'il est tombe quand la file a couru'); shot('f7'); meet('Julien',0); shot('f8'); close()
new(); cmd('sets botrois_ 3'); go(181,98,100,0); check(all(p[4] for p in three()),'on est venu le chercher'); shot('f9')
print('ECHECS',FAIL)
