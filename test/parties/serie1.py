import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Premiere serie de quetes etoffees : les lettres (enquete), la cage de Malor (evasion de nuit), le poteau (echeance).
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
GX,GY=104,124
new(); cmd('days 1'); cmd('sk 9 280'); cmd('sk 8 280')
go(176,79,102,0); meet('Hortense',0); pick('ce papier que vous'); pick('qui'); pick('me renseigner'); OPEN[0]=0
meet('Achille',0); pick('Vous aussi, vous rec'); pick('traverser'); bye()
meet('Perp',0); pick('toujours'); pick('grand monde'); bye()
meet('Hortense',0); pick("J'ai un nom"); shot('accuse'); pick('de quoi le prouver'); shot('accuse2'); bye(); gv(666,2)
print('=== la cage'); go(180,104,128,0)
t=h(GX,GY); n=len(log()); cmd('tele %d 0'%h(104,126)); cmd('hours 14'); cmd('sneak'); cmd('skill %d 0 9'%t,wait=3); shot('evasion'); gv(651,3); check('ronfle' in log()[n:],'evasion silencieuse')
print('=== le poteau'); go(178,79,110,0); meet('Fulbert',0); shot('poteau'); pick('faire de vous'); shot('poteau2'); bye(); gv(639,1)
cmd('days 2'); go(176,79,102,0); go(178,79,110,0); shot('poteau3'); gv(639,4)
print("ECHECS",FAIL)
