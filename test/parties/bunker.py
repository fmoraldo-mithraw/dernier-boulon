import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Le bunker range : gardes aux portes, scribes en robe, intendante a sa table ; puis la meme chose dans une partie deja commencee.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def people(e): return [(str(p[0]),p[1],p[2]) for p in folk(e)]
def rounds(tag):
    go(182,101,96,1); time.sleep(2); p=people(1); print(p)
    check(any('Garde' in n and (x,y)==(97,92) for n,x,y in p) and any('Garde' in n and (x,y)==(103,92) for n,x,y in p),tag+' : deux gardes a l ascenseur')
    check(any((x,y)==(117,92) for n,x,y in p) and any((x,y)==(123,92) for n,x,y in p),tag+' : deux gardes a l armurerie')
    check(any('Scribe' in n for n,x,y in p),tag+' : un scribe au refectoire'); shot('b1_'+tag)
    cmd(f'tele {h(101,86)} 1',wait=1.5); shot('hall1_'+tag); meet('Berthe',1); leave(); OPEN[0]=0
    cmd(f'tele {h(120,109)} 2',wait=1.5); shot('machines_'+tag); cmd(f'tele {h(101,86)} 2',wait=1.5); shot('hall2_'+tag)
new(); rounds('neuve')
print('=== partie deja commencee'); go(180,72,130,0); cmd('sets botidbun 0'); rounds('ancienne')
print("ECHECS",FAIL)
