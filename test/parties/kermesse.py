import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# La Kermesse, sans se battre avant le camp : les quatre quarts par la parole et l'adresse, puis Petit Paul.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def said(w,n): return w in log()[n:]
def who(w,e=0): return [p for p in folk(e) if w in p[0]]
def alive(w,e=0): return [p for p in who(w,e) if not p[3]]
def kill(w,e=0,most=9):
    for _ in range(most):
        l=alive(w,e)
        if not l: break
        cmd('kill %d %d'%(h(l[0][1],l[0][2]),e),wait=.6)
    cmd('endcombat','heal'); time.sleep(1)
S=33554432
new(); cmd(*['sk %d 280'%k for k in (4,5,6,8,11,12,13,14,15,16)]); cmd('stat 6 10','give 41 6000')

print('=== le Peage'); n=len(log()); go(178,66,112,0); check(said('Tour de magie',n),'le mort du Peage'); gv(446,1); shot('k1')
print('=== Suzon'); go(173,66,110,0); shot('k2'); meet('Suzon',0); shot('k3'); pick('Asseyez-vous'); pick('Continuez'); pick('Et vous'); shot('k4'); pick('trois autres'); pick('trois personnes'); shot('k5'); bye(); meet('Suzon',0); check('ne compte plus' in log()[-1500:],'elle a fini de compter'); bye()
print('=== Pipo'); n=len(log()); go(183,122,92,0); check(said('ils rient de temps en temps',n),'les deux rieurs'); shot('k6'); meet('Pipo',0); shot('k7'); pick('Vous êtes Pipo'); shot('k8'); pick('Il me faut'); pick('déjà trouvé'); shot('k9'); bye()
print('=== le stand'); go(176,58,110,0); shot('k10'); usex(60,114,0,S+642); shot('k11'); pick('visages'); shot('k12'); pick('Regarder le fil'); pick('désamorcer'); shot('k13'); bye()
print('=== la fanfare'); n=len(log()); go(186,70,116,0); check(said('jouent du tambour',n),'la fanfare est la'); shot('k14'); meet('Trompette',0); shot('k15'); pick('répétez'); pick('Ils sont contents'); shot('k16'); n=len(log()); bye(); time.sleep(3); check('La carte est complète' in log(),'la carte est complete'); gv(446,2); check(len(alive('Fid'))>=9,'les fideles sont vivants')
print('=== le camp'); n=len(log()); go(190,56,118,0); check(said('La Kermesse. On entend',n),'arrivee au camp'); shot('k17'); 
for i,(x,y) in enumerate(((66,113),(84,108),(102,116),(108,112),(104,107),(82,118))): cmd('tele %d 0'%h(x,y),wait=1); shot('c%d'%i)
meet('Loyal',0); shot('k18'); pick('Pourquoi vous'); shot('k19'); pick('Suzon'); shot('k20'); pick('Retenir'); pick('Parlons des jeux'); shot('k21'); pick('Le couteau'); shot('k22'); pick('Viser la corde'); shot('k23'); pick('Compter avec eux'); pick('Parlons des jeux'); pick('barillet'); shot('k24'); pick('détente'); shot('k25'); 
o=options()[0]; pick('Rendre le revolver par') if any('canon' in x for x in o.values()) else pick('Tenir ton'); shot('k26'); bye()
print('=== Petit Paul'); meet('Petit Paul',0); shot('k27'); pick('se réveillent quand'); shot('k28'); pick('Ils ne se réveillent pas'); shot('k29'); pick('derrière les tentes'); shot('k30'); pick('Attends-moi'); bye()
meet('Loyal',0); pick('gagné deux fois'); shot('k31'); pick('Les prisonniers'); shot('k32'); bye(); cmd('tele %d 0'%h(84,104),wait=2); check(len([p for p in alive('Prisonnier') if not p[4]])==0,'les prisonniers sont partis'); shot('k33')
print('=== la fin'); meet('Loyal',0); pick('dernière représentation'); shot('k34'); n=len(log()); pick('Te battre'); OPEN[0]=0; time.sleep(8); shot('k35'); cmd('heal'); key('space'); time.sleep(5); shot('k36'); kill('Loyal'); gv(446,4); check(said('attend les applaudissements',n),'il attend les applaudissements'); shot('k37')
meet('Petit Paul',0) if alive('Petit Paul') else print('Petit Paul est mort'); shot('k38'); bye(); go(173,66,110,0); meet('Suzon',0); check('onze personnes' in log()[-1500:],'Suzon le sait'); bye()
print("ECHECS",FAIL)
