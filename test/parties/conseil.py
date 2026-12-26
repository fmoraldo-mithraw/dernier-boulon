import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# La politique du bunker : se faire accrediter voix par voix, puis choisir les Fenetres ; et quelques voies annexes.
S=('sk 14 280','sk 12 250','sk 13 250','sk 8 250','sk 10 250','stat 4 9','stat 3 9','stat 0 9','give 41 9000','setg 680 3','setg 684 2','setg 672 0','setg 685 1','setg 638 1')
new(); cmd(*S)
def fin(): leave(); OPEN[0]=0
def niv(e): cmd(f'tele {h(100,98)} {e}'); time.sleep(1)
def ou(n): return next((e for e in (0,1,2) if any(n in p[0] and not p[3] and not p[4] for p in folk(e))),0)
def voir(n): e=ou(n); niv(e); return meet(n,e)
print('=== Durance ne traite pas avec un inconnu'); go(182,96,104,0); voir('Durance'); pick('Laquelle'); pick('combien'); pick("connais l'adresse"); pick('votez quoi'); pick('un par un'); gv(375,1); fin()
print('=== les voix'); voir('Berthe'); pick('Votre voix'); pick('Trois cents dollars'); pick('Entre nous'); fin()
voir('Guibert'); pick('mains nues'); fin(); voir('Guibert'); pick('Votre voix'); pick('meilleure recrue'); fin()
voir('Mélisande'); pick('Votre voix'); pick('Lire le premier'); fin(); voir('Ysolde'); pick('Votre voix'); pick('première chose'); fin()
voir('Hautmont'); pick('accrédité'); pick("J'ai mes voix"); gv(375,2); pick('Messieurs'); fin()
print('=== les Fenetres'); voir('Hautmont'); pick('On murmure'); pick('ont soif'); gv(375,3); fin(); voir('Durance'); pick('votre offre') or pick('combien'); pick('on ouvre les portes'); gv(672,10); fin()
print('=== les voies annexes'); cmd('setg 640 1'); go(175,88,108,0); meet('Moïse',0); pick('quarante-trois lits'); pick('très vieux'); fin(); go(183,74,105,0); meet('Dolor',0); pick('soixante et un lits'); gv(640,7); fin()
cmd('setg 641 1'); go(179,100,60,0); meet('Blaise',0); pick('ticket 43'); gv(641,2); fin(); meet('Rosalie',0); fin(); go(183,74,105,0); cmd('sets bosupomp 1'); meet('Hubert',0); pick('pompe des Rivets'); gv(515,2); fin()
cmd('setg 639 1'); go(173,93,100,0); meet('Firmin',0); pick('nouvelles'); pick('exécuté'); pick('type bien'); fin(); go(178,80,103,0); meet('Prudence',0); pick('cinquante dollars'); pick('Très pro'); pick('Cet homme'); pick('un patron'); gv(639,2); fin()
print("ECHECS",FAIL)
