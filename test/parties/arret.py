import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Arreter le programme : le joint de Colas au reacteur, le code de la direction, la salle videe par la voix d'Horace.
S=('sk 14 280','sk 12 250','sk 13 250','sk 8 250','stat 4 9','stat 3 9','stat 0 9','give 41 5000','setg 680 3','setg 684 2','setg 685 1','setg 672 0')
new(); cmd(*S)
def end_talk(): leave(); OPEN[0]=0
print('=== le joint'); cmd('setg 645 1'); go(182,96,104,0); meet('Léonard',0); pick('regardez souvent'); pick('Je le lui dirai'); end_talk(); cmd(f'tele {h(100,98)} 1'); time.sleep(1); meet('Colas',1); pick('pain grillé'); end_talk(); meet('Colas',1); pick("s'appuie à la pompe"); pick('manque un joint'); end_talk()
print('=== Horace et le site 7'); go(186,64,118,0); meet('Horace',0); end_talk(); cmd('sets bodocteu 1'); go(174,134,112,2); meet('Vasseur',2); pick('cabine vide'); pick('Donnez'); end_talk(); go(186,64,118,0); meet('Clémence',0); pick("L'Abri 47 m'a donné ce"); pick('Vingt personnes'); gv(374,4); pick('Continuez à leur parler'); end_talk()
cmd('sets bovalid_ 1'); print('=== Bruno'); go(174,134,112,2); e=next((e for e in (1,2,0) if any('Bruno' in p[0] for p in folk(e))),1); meet('Bruno',e); pick('validation technique'); pick('joint de Colas'); pick('trop'); end_talk()
print('=== la console'); usex(142,110,2,(2<<24)|553); pick('Forcer') ; pick("[Voir ce qu'il faut pour arrêter"); pick('Entrer le code'); pick('231077') ; pick('Retour'); pick('Retour'); pick('Arrêter le programme'); pick('Oui'); gv(685,12); end_talk()
print('=== apres'); go(182,96,104,0); meet('Onésime',0); end_talk(); meet('Léonard',0); end_talk(); go(173,93,100,0); meet('Basile',0); pick('De quoi est-ce que vous vivez,'); pick('dans la vallée'); end_talk()
print("ECHECS",FAIL)
