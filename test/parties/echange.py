import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Les compagnons et Ginette acceptent l'echange (leur prototype porte l'option 2), et on peut leur donner quelque chose a porter.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: check(False,'il ne repond pas')
def trade(s):
    ok=pick('ce que vous portez') or pick("Qu'est-ce que vous servez"); time.sleep(1.5); shot(s); check(ok,'echange '+s); key('t'); time.sleep(1); key('Escape'); time.sleep(1); leave(); close(); OPEN[0]=0
new(); cmd('stat 3 10','give 41 3000','give 47 2','setg 688 2')
go(174,64,100,2); meet('Iris',2); pick('vous êtes morte'); pick("dans l'escalier"); pick('personne n'); pick('Ca commence'); OPEN[0]=0; close(); mate(550); trade('e1')
cmd('sets bosidoni 3'); go(178,92,108,0); meet('Sidonie',0); pick('venez avec moi'); pick('Marché conclu'); OPEN[0]=0; close(); mate(127); trade('e2')
go(183,126,84,0); meet('Ginette',0); trade('e3')
print('ECHECS',FAIL)
