import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Reputations de l'abri : l'inspecteur, l'article 43, la panne de gris.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def at(): n=len(log()); cmd('where',wait=1); m=re.findall(r'map (\d+) elev (\d) tile (\d+)',log()[n:]); return tuple(int(z) for z in m[-1]) if m else (0,0,0)
def seen(w,n): return w in log()[n:]
def up(x,y,e): cmd('tele %d %d'%(h(x,y),e),wait=1.5)
S=33554432
new(); cmd('days 3'); cmd('give 41 6000')
for k in (6,7,8,9,10,11,12,13,14,15): cmd('sk %d 280'%k)
cmd('setg 685 10','sets boacces_ 2'); go(174,104,88,0)
print('=== inspection'); up(89,92,1); meet('Auguste',1); pick('ne contr'); shot('insp1'); pick('cent soixante-quatre ans de retard'); pick('not'); bye(); gv(93,1)
up(103,90,2); meet('Paulin',2); pick('Inspection g'); shot('insp2'); pick('Go'); bye()
up(120,126,2); meet('Bruno',2); pick('Inspection g'); pick('Quatre centim'); bye()
up(84,95,2); meet('Corbin',2); pick('Inspection g'); pick("Il n'y a pas de 12-C"); shot('insp3'); bye()
up(89,92,1); meet('Auguste',1); pick("L'inspection est termin"); shot('insp4'); pick('Trois postes'); shot('insp5'); bye(); gv(93,4)
print('=== article 43'); up(132,112,2); meet('Vasseur',2); pick('vous inqui'); shot('art1'); pick('compter les portes'); bye()
up(101,97,1); meet('Odilon',1); shot('art2'); pick('gle'); pick('quarante-trois'); pick('dix ans'); pick('Vasseur veut votre mort'); pick('Mourir sur le papier'); bye()
up(114,69,0); meet('Sol',0); pick('certificat de d'); pick('Merci'); bye()
up(101,97,1); meet('Odilon',1); pick('certificat de décès'); shot('art3'); pick('parler à Régis'); bye(); cmd('sets boodifau 3'); meet('Odilon',1); pick('ne comptez pas'); pick('Mettez un chapeau'); bye(); time.sleep(3); gv(96,4); n=len(log()); cmd('who 1',wait=1.5); check(not re.search(r'Odilon[^\n]*hidden 0',log()[n:]),'Odilon est parti')
print('=== gris'); up(120,126,2); meet('Bruno',2); pick('manque quelque chose'); pick('Je vais voir'); bye(); go(187,118,112,0); n=len(log()); up(100,113,0); usex(102,109,0,S+835); shot('futs'); check(seen('sac',n),'le pigment')
go(174,104,88,0); up(120,126,2); meet('Bruno',2); pick('de quoi peindre'); pick('poudre grise'); shot('gris'); bye(); gv(98,2)
print('=== suites'); cmd('days 6'); n=len(log()); go(173,112,104,0); shot('soleil'); check(seen('combinaison bleue',n),'les trois reclasses'); n=len(log()); go(174,104,88,0); check(seen('trois lits',n),'trois lits vides')
n=len(log()); go(175,100,112,0); meet('Mo',0); shot('voisin'); check(seen('Odilon',n),'le voisin'); bye()
print("ECHECS",FAIL)
