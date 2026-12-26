import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=('sk 14 280','sk 15 250','sk 12 200','sk 13 200','stat 4 9','stat 3 9','stat 0 9','stat 1 9','give 41 5000','setg 680 3','setg 684 2','setg 672 1','setg 685 1','setg 690 3','setg 660 1','setg 659 1','setg 688 2')
new(); cmd(*S)
print('=== Péage'); go(178,78,103,0); shot('g3'); meet('Prudence',0); pick('Et si je ne veux pas payer ?'); pick('risque'); pick('sur commande'); pick('victimes'); (pick("J'espère ne jamais avoir le mien.") and pick('Vous avez vu les paladins, sur la route ?')); pick("Et maintenant, qu'est-ce que vous comptez faire ?"); (pick("C'est la première chose sensée que je lis ici.") and pick('Et ça paie bien, le pillage ?')); pick('votre cause'); gv(665,2); f=[p for p in folk(0) if p[0]=='Imprévu']; [cmd(f'talk {h(f[0][1],f[0][2])} 0',wait=1) for _ in range(2)]; cmd(f'look {h(88,98)} 0 {(2<<24)|596}')
go(174,133,111,2); meet('Vasseur',2); pick('autre chose'); pick('trois mois'); pick("Je leur porterai l'argent"); gv(665,3); meet('Gaspard',2); pick('Au bout du compte, qui paie pour'); pick('y gagne'); leave()
go(178,78,103,0); meet('Prudence',0); pick('Voilà les neuf cents dollars'); pick('Voyons'); pick('Ne frappez nulle part. Devenez'); pick('bon côté'); gv(665,4); gv(664,5); meet('Prudence',0); leave()
cmd('setg 664 0','setg 665 1'); meet('Prudence',0); pick('commande de'); pick('même jour'); pick("C'est du grand art."); gv(664,6); gv(660,2); gv(659,2)
print('=== Bilan'); cmd('give 602 1','setg 680 3'); go(174,90,109,1); meet('Auguste',1); leave(); meet('Auguste',1); pick('autres villages'); (pick("Quatre fois ? Et personne n'a jamais vérifié ?") and pick('Je pars chercher vos rapports.')); gv(663,1); t=cmd('inv'); 
import re
cmd('give 602 1','give 603 1','inv'); meet('Auguste',1); pick('Voilà les deux rapports qui vous'); pick('tués'); pick('bilan'); pick('courage'); gv(663,2)
cmd(f'tele {h(133,111)} 2'); meet('Vasseur',2); pick("J'ai lu certains de vos papiers."); pick("J'ai le bilan complet des quatre"); pick('Je préfère le garder.'); leave(); meet('Iris',2); pick('êtes morte'); pick("Vous êtes tombée dans l'escalier."); pick("C'est bien pour ça que personne"); pick('commence bien')
cmd('setm 9 1','sets botech__ 1','sets bocode__ 1','sets bosalle_ 1'); usex(142,110,2,(2<<24)|553); pick('motdepasse2'); pick('[Consulter la liste des sites.]'); pick('Retour'); pick('Inverser'); shot('g4'); pick('Iris'); pick('répondre'); gv(685,17); gv(663,3); meet('Vasseur',2); leave(); iris(); pick("J'aimerais qu'on parle un peu."); pick("j'ai fait du prog"); leave()
go(173,72,103,0); meet('Basile',0); pick('Quoi de neuf'); pick('Comment va'); pick('quoi de neuf'); pick('voisins'); leave(); meet('Ferdinand',0); leave(); vis=[(p[0],p[4]) for p in folk(0) if 'fugi' in p[0] or 'Pala' in p[0]]; print(vis)
print(FAIL)
