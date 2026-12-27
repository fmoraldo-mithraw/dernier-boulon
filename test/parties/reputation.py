import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Les reputations (src/Fame.cs) : message, avertissement avant la fermeture, refus definitif, Auguste, un mort, les gardes a -80, et une vraie action.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def since(n): return log()[n:]
def rep(code,v): n=len(log()); cmd('sets borep%s_ %d'%(code,v),wait=2.5); return since(n)
new(); go(177,131,96,0)
t=rep('pr',-10); check('Providence' in t and '-10' in t,'le message de perte'); shot('rep_perte')
t=rep('pr',-90); check('-45' in t and 'attention' in t,'l avertissement passe avant la fermeture')
meet('Fulgence',0); check(OPEN[0]==1,'averti, on nous parle encore'); shot('rep_froid'); leave(); OPEN[0]=0
t=rep('pr',-60); check('fini' in t,'la ville se ferme'); n=len(log()); meet('Fulgence',0); check(OPEN[0]==0,'le maire refuse de parler'); shot('rep_refus')
t=rep('pr',40); time.sleep(1); go(183,80,99,0); go(177,131,96,0); meet('Fulgence',0); check(OPEN[0]==0,'le refus est definitif')
meet('Dolor',0) if False else None
go(183,100,103,0); meet('Dolor',0); check(OPEN[0]==1,'les autres villes parlent toujours'); leave(); OPEN[0]=0
rep('ab',-60); t=rep('ab',-60); check('Auguste' in t,'il reste Auguste'); go(174,104,88,0); cmd('tele %d 1'%h(89,92),wait=1.5); meet('Auguste',1); check(OPEN[0]==1,'Auguste parle encore')
pick('Plus personne ne me parle'); leave(); OPEN[0]=0; cmd('gets botech__'); shot('rep_auguste')
print('=== un mort'); go(175,92,106,0); n=len(log()); slay('Mo',0); time.sleep(2.5); check('Bonne-Entente' in since(n) and '-30' in since(n),'tuer coute trente points')
print("ECHECS",FAIL)
