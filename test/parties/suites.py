import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Les consequences differees (src/Echo.cs) : on fait tout, on attend, et on va voir.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def go2(m,x,y,words,name):
    n=len(log()); go(m,x,y,0); time.sleep(1); shot(name); check(words in log()[n:],name)
new(); cmd('days 1')
for g,v in ((691,3),(651,3),(639,6),(654 if False else 650,3),(648,3)): cmd('setg %d %d'%(g,v))
for k,v in (('bocabine',3),('boseau__',2),('bonavets',1),('boepreuv',4)): cmd('sets %s %d'%(k,v))
go(176,79,102,0); cmd('days 20')
go2(180,104,128,"La cage de Malor",'odette'); meet('Odette',0); shot('odette2'); bye(); meet('Beau',0); shot('beaufrere'); bye()
go2(178,82,111,"Remplacement",'poteau')
go2(181,100,95,"couverture neuve",'reserve'); meet('Dame Charit',0); shot('charite'); bye()
go2(186,100,100,"six paires de chaussures",'cabine'); meet('Horace',0); bye()
go2(179,113,127,"pompe fume",'pompe'); meet('Bertille',0); shot('bertille'); bye()
go2(182,100,108,"navets",'tribut'); check('Initi' in log(),'Colin'); meet('On',0); bye()
go2(173,100,103,"Quelqu'un tousse",'nino'); meet('Nino',0); shot('nino2'); bye()
print("ECHECS",FAIL)
