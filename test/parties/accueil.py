import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Le garde de l'entree parle le premier, envoie voir Brandt, et Brandt envoie voir Solene.
new(); cmd('setg 680 3','setg 684 2','give 41 1000','sk 14 200')
print('=== le garde parle le premier'); n=len(log()); go(174,103,94,0); time.sleep(6); t=log()[n:]; ok='Pip-Boy' in t or 'Pip-Boy' in str(show())
print('   OK il accueille' if ok else '!!! le garde ne parle pas'); shot('accueil1'); OPEN[0]=1; pick("si je n'avais pas eu"); pick('deux questions'); leave(); OPEN[0]=0
print('=== il se souvient'); meet('Régis',0); shot('accueil2'); pick('trouver Brandt'); leave(); OPEN[0]=0
print('=== Solene ne parle pas encore du certificat'); meet('Solène',0); leave(); OPEN[0]=0
meet('Brandt',0); shot('accueil3'); leave()
print("ECHECS",FAIL)
