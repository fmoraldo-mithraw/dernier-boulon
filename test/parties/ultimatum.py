import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Menacer Vasseur ne met pas l'abri a dos tant qu'on n'a pas choisi de se battre ; une reponse anodine ramene au menu.
new(); cmd('setg 680 3','setg 684 2','give 41 1000'); go(174,103,94,0); time.sleep(5); OPEN[0]=1; leave(); OPEN[0]=0
print('=== ultimatum'); meet('Vasseur',2); pick("Tout ça s'arrête"); shot('ultimatum'); ok=pick('autre moyen'); ok=pick('renseignement') and ok
print('   OK retour au menu' if ok and OPEN[0] else '!!! pas de retour au menu'); pick("Tout ça s'arrête"); pick("Baisser ton arme.]"); print('   OK on se reprend' if OPEN[0] else '!!! conversation fermee'); leave(); OPEN[0]=0
print("=== personne n'attaque"); time.sleep(4); r=meet('Vasseur',2); print('   OK elle parle encore' if r else '!!! elle ne parle plus'); leave(); OPEN[0]=0
print("ECHECS",FAIL)
