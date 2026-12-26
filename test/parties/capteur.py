import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Le capteur de Corbin se bricole au puits, et la reponse ne vient qu'ensuite ; Iris ne parle de partir qu'apres avoir parle des gens.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def seen(t): return any(t in v for v in options()[0].values())
new(); cmd('setg 685 1','setg 686 1','give 598 1')
print('=== avant'); go(174,64,100,2); meet('Corbin',2); show(); check(not seen('Demandez donc'),'pas de capteur sans bricolage'); check(seen('Mentir'),'on peut mentir'); shot('avant'); leave(); OPEN[0]=0
print('=== Iris'); meet('Iris',2); check(not seen('en vrai'),'pas de depart au premier bonjour'); pick('au village'); pick('amitié'); check(seen('en vrai'),'la question vient apres'); shot('iris'); leave(); OPEN[0]=0
print('=== puits'); go(173,82,97,0); time.sleep(4); cmd('sk 13 250'); cmd(f'skill {h(80,94)} 0 13',wait=2); shot('puits')
print('=== apres'); go(174,64,100,2); meet('Corbin',2); show(); check(seen('Demandez donc'),'le capteur bricole'); check(not seen('Mentir'),'plus besoin de mentir'); pick('Demandez donc'); shot('apres'); gv(686,4)
print('=== machines a cliquer'); leave(); OPEN[0]=0; usex(142,110,2,(2<<24)|553); check(OPEN[0]==1,'la console de l abri'); shot('console'); leave(); OPEN[0]=0
usex(99,101,0,(2<<24)|171); check(OPEN[0]==1,'le terminal de la grande porte'); leave(); OPEN[0]=0
go(182,96,104,0); usex(101,87,0,(2<<24)|38); check(OPEN[0]==1,'l ascenseur du bunker'); leave(); OPEN[0]=0
print('=== Iris et le registre'); cmd('setg 687 1','setg 688 1'); go(174,103,94,0); time.sleep(4); OPEN[0]=1; leave(); OPEN[0]=0
meet('Brandt',0); check(pick('rayer Iris'),'on peut demander sans le dossier'); shot('rayer'); check(not seen('Justement'),'pas de dossier en poche'); leave(); OPEN[0]=0; gv(688,1)
cmd('setg 687 4'); meet('Brandt',0); pick('rayer Iris'); shot('refus'); check(not seen('dossier'),'il refuse apres Vasseur'); leave(); OPEN[0]=0; gv(688,1)
cmd('setg 687 3'); meet('Brandt',0); pick('en rayer Iris'); gv(688,2); leave(); OPEN[0]=0
print('=== Rivets : la brouette et Marcel'); go(179,96,56,0); cmd('setg 654 1'); usex(92,52,0,(2<<24)|368); shot('brouette'); gv(654,2)
meet('Anselme',0); check(seen('brochettes'),'Anselme peut l apprendre'); leave(); OPEN[0]=0
usex(111,128,0,(2<<24)|904); cmd('sk 13 250'); cmd(f'skill {h(111,128)} 0 13',wait=2); shot('pompe'); gv(515,2)
check(meet('Marcel',0),'Marcel est au bar'); shot('marcel'); leave(); OPEN[0]=0
print('=== Bonne-Entente : l equipe de cloture parle d abord'); cmd('setg 690 1','give 41 700'); go(175,71,104,0); meet('Moïse',0); check(pick('un journal'),'le journal'); check(seen('trois cents'),'il le vend'); shot('moise'); pick('Voilà trois cents'); leave(); OPEN[0]=0
for _ in range(30):
    time.sleep(1); 
    if 'service de cl' in log()[-6000:]: break
time.sleep(1); show(); shot('cloture'); check('service de cl' in log()[-6000:],'ils se presentent'); check(pick('Pour trois cents dollars'),'ils parlent avant de tirer'); pick('jamais été aussi'); time.sleep(3); cmd('who 0'); shot('partis'); check(meet('Moïse',0),'pas de combat'); leave(); OPEN[0]=0
print('=== chacun a sa place'); go(183,90,99,0); check(meet('Dolorès',0),'Dolores au jardin'); shot('dolores'); leave(); OPEN[0]=0; check(any('Pradel' in str(f[0]) for f in folk(0)),'Pradel est au bar')
go(182,96,108,0); check(meet('Léonard',0),'Leonard devant le puits'); shot('leonard'); leave(); OPEN[0]=0
print("ECHECS",FAIL)
