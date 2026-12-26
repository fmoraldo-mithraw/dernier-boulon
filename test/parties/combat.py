# Recompense de l'assaut, puis le bunker de la Confrerie en ennemi.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
new(); cmd('stat 0 9','stat 4 9','setg 684 2','setg 658 2','setg 672 8','setg 685 19')
go(174,133,111,2); meet('Durance',2); pick('Comment connaissiez-vous ma'); pick("[Prendre l'armure"); gv(658,7)
cmd('setg 658 0','setg 672 1','setg 685 1','stat 7 900','heal'); go(182,99,110,2); cmd('setm 7 1'); time.sleep(6); t=cmd('see 2'); print('COMBAT','combat 1' in t); shot('c0')
for i in range(12): cmd('heal',wait=0.2); key('space',wait=2.5)
shot('c1'); print([p for p in folk(2)]); cmd('hp')
f=[p for p in folk(2) if 'Durance' in p[0]]; cmd(f'kill {h(f[0][1],f[0][2])} 2',wait=2); gv(672,6)
print('ECHECS',FAIL)
