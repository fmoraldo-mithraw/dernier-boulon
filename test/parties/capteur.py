import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Le capteur de Corbin se bricole au puits, et la reponse ne vient qu'ensuite ; Iris ne parle de partir qu'apres avoir parle des gens.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def seen(t): return any(t in str(o) for o in (options() or []))
new(); cmd('setg 685 1','setg 686 1','give 598 1')
print('=== avant'); go(174,64,100,2); meet('Corbin',2); show(); check(not seen('Demandez donc'),'pas de capteur sans bricolage'); check(seen('Mentir'),'on peut mentir'); shot('avant'); leave(); OPEN[0]=0
print('=== Iris'); meet('Iris',2); check(not seen('en vrai'),'pas de depart au premier bonjour'); pick('au village'); pick('amitié'); check(seen('en vrai'),'la question vient apres'); shot('iris'); leave(); OPEN[0]=0
print('=== puits'); go(173,82,97,0); time.sleep(4); cmd('sk 13 250'); cmd(f'skill {h(80,94)} 0 13',wait=2); shot('puits')
print('=== apres'); go(174,64,100,2); meet('Corbin',2); show(); check(seen('Demandez donc'),'le capteur bricole'); check(not seen('Mentir'),'plus besoin de mentir'); pick('Demandez donc'); shot('apres'); gv(686,4)
print('=== machines a cliquer'); leave(); OPEN[0]=0; usex(142,110,2,(2<<24)|553); check(OPEN[0]==1,'la console de l abri'); shot('console'); leave(); OPEN[0]=0
usex(99,101,0,(2<<24)|171); check(OPEN[0]==1,'le terminal de la grande porte'); leave(); OPEN[0]=0
go(182,96,104,0); usex(101,87,0,(2<<24)|38); check(OPEN[0]==1,'l ascenseur du bunker'); leave(); OPEN[0]=0
print('=== Iris declaree morte'); cmd('setg 687 1','setg 688 1','give 41 500'); go(174,103,94,0); time.sleep(4); OPEN[0]=1; leave(); OPEN[0]=0; meet('Brandt',0); pick('rayer Iris'); shot('rayer'); pick('Déclarez-la'); gv(688,2); leave()
print("ECHECS",FAIL)
