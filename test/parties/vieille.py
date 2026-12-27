import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# A jouer avec les cartes deja installees (test/vieille.sh) : ce que les scripts de carte ajoutent a une partie commencee avec une version plus ancienne.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def has(e,name,x=None,y=None): return any(name in str(p[0]) and (x is None or (p[1],p[2])==(x,y)) for p in folk(e))
def said(t,n=2500): return t in log()[-n:]
new()
for m,x,y in ((179,96,56),(183,90,99),(180,72,138),(182,96,108)): go(m,x,y,0)      # premiere visite
cmd('tele %d 1'%h(101,86)); cmd('tele %d 2'%h(101,86))
for f in ('borivfai','bopradfa','bogatzer','bogatbun','botidriv','botidneu','botidbun','bowelriv','bowelzer','bowelbun','bowelneu'): cmd('sets '+f+' 0',wait=.2)
print('=== Rivets'); go(179,96,56,0); cmd('setg 654 1'); usex(92,52,0,(2<<24)|368); gv(654,2); usex(111,128,0,(2<<24)|904); check(said('Elle tousse'),'la pompe est la'); shot('v_pompe'); ou=[(q[1],q[2]) for q in folk(0) if 'Marcel' in str(q[0])]; print('Marcel',ou); check(len(ou)==1 and 108<=ou[0][0]<=126 and 110<=ou[0][1]<=124,'Marcel est au bar'); usex(118,132,0,(2<<24)|383); check(said('Rosalie pose'),'le puits de Rosalie repond')
print('=== Neuf-Cents'); go(183,121,90,0); check(has(0,'Pradel'),'Pradel'); check(has(0,'Dolor',100,106),'Dolores au jardin'); shot('v_bar')
print('=== Zero'); go(180,72,138,0); usex(76,136,0,(2<<24)|450); check(said('manivelle tourne'),'le puits eboule'); shot('v_puits'); usex(104,124,0,(2<<24)|77); check(said('Malor qui a la'),'le portail'); shot('v_cage')
print('=== Bunker'); go(182,96,108,0); check(has(0,'onard',101,116),'Leonard au puits')
for e in (1,2): cmd('tele %d %d'%(h(101,86),e),wait=1.5); shot('v_hall%d'%e); check(has(e,'Garde',97,92) and has(e,'Garde',103,92),'gardes a l ascenseur, niveau %d'%e); check(has(e,'Scribe'),'scribe, niveau %d'%e)
cmd('tele %d 2'%h(120,109),wait=1.5); shot('v_machines'); cmd('tele %d 1'%h(120,109),wait=1.5); shot('v_infirmerie'); cmd('tele %d 1'%h(103,109),wait=1.5); shot('v_refectoire'); cmd('tele %d 2'%h(80,109),wait=1.5); shot('v_reliques')
check(has(1,'Berthe',107,79),'Berthe a sa table'); 
def there(pid,x,y,e): n=len(log()); cmd(f'use {h(x,y)} {e} {(2<<24)|pid}',wait=.6); return 'nothing' not in log()[n:]
check(there(604,106,81,1) and there(184,101,73,1) and there(11,95,72,1) and there(39,110,80,2) and there(184,101,73,2),'les salles d ascenseur sont meublees'); check(not there(160,93,74,1) and not there(585,118,116,2),'les vieux meubles sont partis')
print("ECHECS",FAIL)
