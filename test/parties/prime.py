# La Kermesse rasee : les prisonniers se liberent un par un, Petit Paul a sa suite, le karma monte, et la Confrerie paie. Puis les trois primes.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def val(n): k=len(log()); cmd('gvar %d'%n,wait=.4); return int(log()[k:].split('gvar %d = '%n)[1].split()[0])
def tied(): return [p for p in folk(0) if 'Prisonn' in p[0] and not p[4]]
new(); go(190,84,104,0); cmd('stat 7 900','heal'); t=tied(); check(len(t)==3,'trois prisonniers'); meet('Prisonnier',0); check('Deux cent huit' not in log(),'pas de liberte tant que la troupe est la')
n=len(log())
for who in ('Forain','Monsieur Loyal'): slay(who,0,20) if who!='Forain' else [cmd('kill %d 0'%h(p[1],p[2]),wait=.3) for p in folk(0) if 'Forain' in p[0]]
time.sleep(1); check('paie pour ce genre de nouvelles' in log()[n:],'le camp est rase'); shot('r0'); k=val(0); cmd('endcombat')
for p in tied(): n=len(log()); cmd('tele %d 0'%h(p[1]+1,p[2]+2),wait=.8); talk(p[1],p[2],0); time.sleep(1); shot('r%d'%(p[1]-79))
check(val(0)==k+45,'karma des prisonniers'); time.sleep(30); print(tied()); check(len(tied())==0,'ils sont partis'); go(173,66,110,0); go(190,84,104,0); check(len(tied())==0,'et ils ne reviennent pas')
meet('Petit Paul',0); check('Musique finie' in log()[-3000:],'Petit Paul sait que la musique est finie'); shot('r9'); close()
cmd('sets borasrel 1','sets boraspea 1'); go(182,100,98,2); meet('Hautmont',2); shot('h0'); pick('des nouvelles des camps'); shot('h1'); pick('Kermesse'); shot('h2'); pick('Asseyez-vous'); pick("Ce n'est pas tout"); pick('Coupe-Route'); pick('Il ne vous'); pick("Ce n'est pas tout"); pick('plus de Péage'); shot('h3'); pick('un reçu'); pick('le dernier des trois'); shot('h4'); n=len(log()); cmd('count 239'); check('carries 239: 1' in log()[n:],"l'armure de Hautmont"); close()
print('ECHECS',FAIL)
