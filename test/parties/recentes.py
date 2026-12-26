import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Les histoires recentes : le maire et son bouton, la corde du Zero, le Tribut et ses peaux. Les GVAR suivies par Dsl.Follow servent de temoins.
S=('sk 14 280','sk 15 250','sk 10 200','sk 13 200','sk 17 200','stat 4 9','stat 3 9','stat 0 9','give 41 5000','setg 680 3','setg 684 2')
new(); cmd(*S)
print('=== Providence : le maire'); go(177,100,103,0); meet('Fulgence',0); pick('Qui en aurait'); pick('demander'); gv(727,1); shot('n0')
print('=== Vis-a-Vis : le bouton'); go(176,93,100,0); meet('Achille',0); pick('Zéro'); pick('Personne'); pick('six boutons'); pick('reste cinq'); pick('loin')
go(177,100,103,0); meet('Fulgence',0); pick('Voilà un bouton'); gv(727,5); pick('détail'); meet('Félicité',0); leave()
print('=== Le Zero : la corde'); go(180,98,105,0); meet('Gédéon',0); pick('compté le chien'); pick('Félicitez'); gv(514,1); print([p[:3] for p in folk(0) if 'orde' in p[0] or 'Casimir' in p[0]]); shot('n1')
print('=== Le Tribut'); cmd('give 276 10'); go(182,96,104,0); meet('Onésime',0); pick('manque quelque'); pick('Dix peaux'); gv(495,2); pick('appétit'); shot('n2'); meet('Onésime',0); pick('des soucis'); gv(694,1); leave()
print('=== Les Rivets'); go(179,100,60,0); meet('Gaston',0); pick('raconte'); pick('Rince'); pick('bouteille'); pick('Une autre'); leave(); meet('Rosalie',0); pick('Réparer la pompe'); gv(515,2); leave()
print("ECHECS",FAIL)
