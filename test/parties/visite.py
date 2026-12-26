# Captures des lieux, de la carte du monde et des plans de ville.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
new(); cmd('setg 684 2','sk 14 280','give 41 5000','stat 4 9')
for n,m,x,y,e in (('v_hall',175,82,103,0),('v_b1a',182,84,84,1),('v_b1b',182,101,98,1),('v_b1c',182,120,84,1),('v_b1d',182,100,117,1),('v_b2a',182,84,90,2),('v_b2b',182,100,110,2),('v_b2c',182,121,84,2),('v_b2d',182,84,117,2),('v_pas',181,98,100,0),('v_riv',179,96,108,0),('v_neu',183,96,103,0)): go(m,x,y,e); shot(n)
go(173,97,75,0); meet('Aldric',0); pick("Et si quelqu'un savait où se"); pick('Lui tendre'); pick('Vous pouvez compter sur ma')
meet('Firmin',0); pick("Qu'est-ce qui se passe, dans la"); pick("Il y a d'autres villages, dans le"); pick('Et pourquoi vous ne parlez pas de Neuf-Cents'); leave()
go(173,72,103,0); cmd('world',wait=5); shot('w_map'); key('t',wait=2); shot('w_plan'); key('1',wait=6); cmd('where'); shot('w_in')
