import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# La cage de Malor est fermee par un portail cadenasse, qui s ouvre quand l affaire est reglee.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def seen(t): return any(t in v for v in options()[0].values())
print('=== la cage du Zero'); new(); go(180,104,128,0); usex(104,124,0,(2<<24)|77); shot('cage'); check('Malor qui a la' in log()[-3000:],'le portail est cadenasse'); check(meet('Odette',0),'on parle a Odette'); leave(); OPEN[0]=0
cmd('setg 651 2'); usex(104,124,0,(2<<24)|77); shot('cage_ouverte'); check(log()[-1500:].count('Malor qui a la')==0,'affaire reglee, il s ouvre')
print('=== le puits du Zero'); go(180,72,138,0); cmd('sk 13 250'); usex(76,136,0,(2<<24)|450); shot('puits_zero'); cmd(f'skill {h(76,136)} 0 13',wait=2); check('seau redescend' in log()[-3000:],'le puits se repare'); check('points d' in log()[-3000:],'l experience s affiche'); meet('Zoé',0); leave(); OPEN[0]=0; check(meet('Zoé',0) and 'Zéphyrin s' in log()[-4000:],'Zoe le sait'); leave(); OPEN[0]=0
print('=== machines de Dernier Boulon'); go(173,82,97,0); usex(80,94,0,(2<<24)|383); check(said('eau') if 'said' in globals() else 'eau' in log()[-900:],'le puits du village'); usex(128,80,0,(2<<24)|656); cmd('tele %d 2'%h(127,69)); usex(127,67,2,(2<<24)|171); check(OPEN[0]==1,'l interphone'); leave(); OPEN[0]=0
print('=== la presse de Clovis'); cmd('setg 635 1'); go(173,114,90,0); usex(118,93,0,(2<<24)|589); shot('presse'); cmd(f'skill {h(118,93)} 0 13',wait=2); check('homme de plus' in log()[-1500:],'la presse se repare'); go(179,72,104,0); meet('Clovis',0); check(pick('cran de sécurité'),'Clovis l apprend'); gv(635,3); leave(); OPEN[0]=0
print('=== les peaux'); go(182,96,104,0); meet('Onésime',0); pick('prochain tribut'); check(seen('Je vais les chercher') and not seen('Suivre des traces'),'sans peaux, on promet'); leave(); OPEN[0]=0
print("ECHECS",FAIL)
