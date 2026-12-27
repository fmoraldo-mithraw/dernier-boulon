# Les gardes et les paladins du bunker sont armes : ils tirent quand on les attaque.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
new(); n=len(log()); go(182,100,98,1); print(folk(1)[:14]); f=[p for p in folk(1) if 'Garde' in p[0] and not p[3]][0]; cmd('tele %d 1'%h(f[1]+2,f[2]+2),wait=1); shot('a0'); cmd('setm 7 1'); time.sleep(8); shot('a1'); key('space',wait=6); shot('a2'); cmd('hp'); print([l for l in log()[n:].split('\n') if 'MSG' in l][-6:])
cmd('kill %d 1'%h(f[1],f[2]),wait=2); cmd('loot %d 1'%h(f[1],f[2]),wait=1.5); cmd('inv',wait=1); print(log()[-700:])
print('ECHECS',FAIL)
