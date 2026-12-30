import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Les histoires recentes : le maire et son bouton, la corde du Zero, le Tribut et ses peaux. Les GVAR suivies par Dsl.Follow servent de temoins.
S=('sk 14 280','sk 15 250','sk 10 200','sk 13 200','sk 17 200','stat 4 9','stat 3 9','stat 0 9','give 41 5000','setg 680 3','setg 684 2')
new(); cmd(*S)
print('=== Providence : le maire'); go(177,100,103,0); meet('Fulgence',0); pick('Et qui pourrait vous donner un'); pick('Je vais me renseigner'); gv(727,1); shot('n0')
print('=== Vis-a-Vis : le bouton'); cmd('sets bosubout 1'); go(176,93,100,0); meet('Achille',0); pick('Oui : zéro.'); pick('Personne'); pick('six boutons'); pick('reste cinq'); pick('loin')
go(177,100,103,0); meet('Fulgence',0); pick('Je vous ai trouvé un bouton en'); gv(727,5); pick('détail'); meet('Félicité',0); leave()
print('=== Le Zero : la corde'); go(180,98,105,0); meet('Gédéon',0); pick('Est-ce que vous avez pensé à'); pick('Félicitez'); gv(514,1); print([p[:3] for p in folk(0) if 'orde' in p[0] or 'Casimir' in p[0]]); shot('n1')
print('=== Le Tribut'); cmd('give 276 10'); go(182,96,104,0); meet('Onésime',0); pick('prochain tribut'); pick("J'ai justement dix peaux de"); gv(495,2); pick('appétit'); shot('n2'); meet('Onésime',0); pick('se nourrir toute seule'); gv(694,1); leave()
print('=== Les Rivets'); go(179,100,60,0); meet('Gaston',0); pick('raconte'); pick('Continue à bien rincer.'); pick('bouteille'); pick('Une autre'); leave(); meet('Rosalie',0); pick('avant ton puits'); leave(); cmd('sets bosupomp 1'); meet('Rosalie',0); leave(); cmd('sk 13 250'); usex(111,128,0,(2<<24)|904); shot('pompe'); cmd(f'skill {h(111,128)} 0 13',wait=2); cmd('gvar 515'); gv(515,2); leave()
print('=== Un echec coute la journee'); cmd('sk 13 -200'); go(182,96,104,0); cmd('sets bopuits_ 1'); meet('Léonard',0); pick('Et avec du cuir'); pick('regarder cette pompe'); w=f'skill {h(102,120)} 0 13'; cmd(w,wait=2); print('   OK rate' if 'botte et demie' in log()[-1500:] else '!!! pas de jet'); cmd('sk 13 250'); cmd(w,wait=2); print('   OK plus de jet aujourd hui' if 'Reviens demain' in log()[-1500:] else '!!! le jet est encore la'); cmd('days 1'); cmd(w,wait=2); print('   OK le jet est revenu' if 'elle' in log()[-1500:] and 'presque claire' in log()[-1500:] else '!!! le jet n est pas revenu')
print('=== Deux jours plus tard, la corde'); cmd('days 2'); go(180,98,105,0); print([p for p in folk(0) if 'orde' in p[0] or 'Casimir' in p[0]]); shot('n3'); meet('Casimir',0); pick("Demandez-lui donc ce qu'il en pense."); gv(514,2); pick('dents'); time.sleep(3); print([p for p in folk(0) if 'orde' in p[0] or 'Casimir' in p[0]]); meet('Gédéon',0); leave(); OPEN[0]=0
print('=== Carmin mort, ses hommes suivent'); go(184,96,104,0); f=[p for p in folk(0) if 'Carmin' in p[0]]; print(f); f and cmd(f'kill {h(f[0][1],f[0][2])} 0',wait=2); gv(694,3); go(182,96,104,0); print([p for p in folk(0) if 'Coupe' in p[0]]); meet('Gontran',0); pick('tes tourelles tireront'); pick('Dans trente ans'); pick('Page douze'); close(); meet('Onésime',0); pick('Le chef des Coupe-Route est mort'); pick('Te retourner'); close(); time.sleep(4); print([p for p in folk(0) if 'Coupe' in p[0]]); shot('n4')
for _ in range(8):   # ils bougent : on relit leur place a chaque coup
    cmd('endcombat','heal'); f=[p for p in folk(0) if 'Coupe' in p[0] and not p[3] and not p[4]]
    if not f: break
    cmd(f'kill {h(f[0][1],f[0][2])} 0')
print('   OK embuscade finie' if not f else '!!! il en reste %d'%len(f)); close()
cmd('endcombat','heal'); time.sleep(2); meet('Onésime',0); pick("Ceux qui m'avaient suivi"); pick('Merci'); gv(694,3)
print('=== Leonard et son fils'); cmd('sets bopuits_ 1'); cmd('sk 13 200','sk 8 250','setg 672 0','setg 694 0'); go(182,96,104,0); meet('Léonard',0); pick('regardez souvent'); pick('Je le lui dirai'); close(); cmd(f'tele {h(100,98)} 1'); time.sleep(1); meet('Colas',1); pick("s'appuie à la pompe"); pick('manque un joint'); pick('Seulement pour la pompe.'); close(); cmd(f'tele {h(96,104)} 0'); time.sleep(1); meet('Léonard',0); pick("J'ai vu votre fils, au bunker. Il"); pick('A demain matin, Léonard.'); close()
print('=== Site 7'); go(186,64,118,0); meet('Horace',0); pick('Je vais vous chercher un docteur'); leave(); OPEN[0]=0; gv(695,1); cmd('setg 685 1'); go(174,134,112,2); meet('Vasseur',2); pick('cabine vide'); pick('Donnez'); gv(374,1); close(); go(186,64,118,0); meet('Clémence',0); pick("L'Abri 47 m'a donné ce"); pick('Vingt personnes'); gv(374,4); pick('Continuez'); close(); go(174,134,112,2); meet('Vasseur',2); leave(); OPEN[0]=0
go(186,64,118,0); meet('Tibère',0); pick('Le suivre'); pick('Prendre la'); close(); shot('n5')
print('=== Basile'); go(173,93,100,0); meet('Basile',0); pick('De quoi est-ce que vous vivez,'); pick('dans la vallée'); leave(); OPEN[0]=0
print("ECHECS",FAIL)
