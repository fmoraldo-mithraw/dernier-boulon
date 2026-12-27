# Les scenes ajoutees a la relecture : le poteau, l'infirmerie, Marcel, les lits de Neuf-Cents, le Coeur vole a la main, le J.E.K.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=('sk 14 280','sk 15 250','sk 12 200','sk 13 280','sk 10 200','sk 8 280','sk 7 200','stat 4 9','stat 3 9','stat 0 9','give 41 5000','setg 680 3','setg 684 2')
new(); cmd(*S)
print('=== Dernier Boulon'); go(173,74,106,0); meet('Basile',0); pick("Arroyo"); pick('Vingt peaux'); pick("Donne-moi cent dollars, et je n'en parlerai pas aux chasseur"); pick('famille'); f=[p for p in folk(0) if p[0]=='Habitante']; [cmd(f'talk {h(f[k%len(f)][1],f[k%len(f)][2])} 0',wait=1) for k in (0,1,0,1)]
go(173,93,98,0); meet('Josette',0); pick("Racontez-moi comment c'était,"); pick('mon grand-p'); pick('Il buvait'); leave()
print('=== Rivets'); go(179,94,72,0); shot('n_marcel'); meet('Marcel',0); pick('Qu\'est-ce que tu bois'); pick('Donne-moi celui qui est vrai.'); gv(679,1); pick('Tu devrais'); pick('Tu saurais où trouver du Jet,'); leave()
cmd('setg 654 1'); meet('Anselme',0); pick('Les affaires'); pick('vole vos'); pick("m'en occupe"); leave()
print('=== Peage'); go(178,92,106,0); shot('n_poteau'); meet('Fulbert',0); pick("Qu'est-ce que vous avez"); (pick("Et vous, vous l'auriez montrée, votre maison ?") and pick('Mais personne ne lit les formulaires, ici ?')); pick("Alors quelqu'un pourrait lui lire"); pick("Et qu'est-ce qu'ils vont faire de vous ?"); leave(); gv(639,1); meet('Colin',0); leave()
meet('Prudence',0); pick('Et si je ne veux pas payer ?'); pick('risque'); pick("Je voulais vous parler de l'homme du poteau."); pick("J'ai lu son formulaire"); pick('justice'); gv(639,3); meet('Fulbert',0); leave(); f=[p for p in folk(0) if p[0]=='Voyageur']; print(len(f),'dans la file'); [cmd(f'talk {h(p[1],p[2])} 0',wait=1) for p in f]
go(173,72,103,0); go(178,92,106,0); print('Fulbert parti :',[p for p in folk(0) if 'Fulbert' in p[0]])
cmd('setg 639 1'); go(173,72,103,0); go(178,92,106,0); meet('Prudence',0); pick("Je voulais vous parler de l'homme du poteau."); pick('Une place assise'); time.sleep(2); gv(639,4); leave(); time.sleep(3); print('Fulbert mort :',[p for p in folk(0) if 'Fulbert' in p[0]])
print('=== Bunker'); go(182,118,108,1); shot('n_infirmerie'); meet('Lambert',1); pick("Un coup de soleil, sous terre ? Comment est-ce qu'on attrape"); pick('Et la crème, elle lui fait du'); pick("Je vais en parler à l'Ancien"); gv(638,1); meet('Josse',1); pick('Qui vous a'); leave()
go(182,120,84,2); meet('Hautmont',2); pick('ce frère brûlé'); pick('fauteuil de Taillefer'); gv(638,2); pick('démocratie'); go(182,118,108,1); meet('Lambert',1); leave(); meet('Josse',1); leave()
print('=== Abri : le Coeur, a la main'); cmd('setg 685 1','setg 672 1','setg 658 1'); go(174,133,111,2)
for _ in range(4):
    usex(142,110,2,(2<<24)|553)
    if not pick("Démonter le Coeur"): break
    if 'succion' in options()[1]: break
    leave()
gv(658,4); leave(); cmd('inv')
cmd('setg 658 0','setg 672 5'); meet('Bruno',2); leave(); meet('Bruno',2); pick("Jardin d'Eden"); pick("Et la mallette, vous l'avez"); leave(); meet('Vasseur',2); pick('De quelles données parlez-vous ?'); pick('Et Arroyo'); pick('sécheresse'); leave()
print('=== Neuf-Cents'); cmd('setg 685 12'); go(183,96,103,0); meet('Dolor',0); pick('Neuf-Cents'); pick("Et qu'est-ce que vous avez fait, ensuite ?"); pick('de la place'); gv(640,1); leave(); meet('Dolor',0); pick('lits libres'); pick('La porte est ouverte'); gv(640,2); leave(); meet('44',0); leave(); meet('Hubert',0); leave(); meet('Hubert',0); pick('mois de mars'); leave(); f=[p for p in folk(0) if 'Goule' in p[0]]; [cmd(f'talk {h(p[1],p[2])} 0',wait=1) for p in f[:4]]
print('=== Providence, sans caisses'); go(177,100,95,0); meet('Félicité',0); leave(); usex(103,88,0,(2<<24)|1820); leave()
print('ECHECS',FAIL)
